#!/usr/bin/env uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "beautifulsoup4",
#     "httpx",
#     "pandas",
#     "pycryptodome",
#     "pdbpp",
# ]
# ///
import asyncio
import base64
import csv
import json
import os
from datetime import datetime
from typing import Literal, final

import httpx
import pandas as pd
from bs4 import BeautifulSoup
from Crypto.Cipher import PKCS1_v1_5
from Crypto.PublicKey import RSA

# The RSA Public Key String as seen in the JS encrypt function
_RSA_PUBLIC_KEY_PEM = """-----BEGIN PUBLIC KEY-----
MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC82Gt72tYMWhZsxs79+VFHgFP2
kxeFvCuD/eg3NJOXAG9MMMDGzdQCCcbHDUXSHpwRE4ghacQrbr//JfBv+X5ZOeWU
fnw3GUdlC+1CiPLlGzK/5oAl/hoKwaVt8K6MKqZphFsm5ftJbnc8xGNrbVG+AXB0
bIAHZuvUILyfQV0+RwIDAQAB
-----END PUBLIC KEY-----"""


def encrypt_password_rsa(
    plaintext_password: str, public_key_pem: str = _RSA_PUBLIC_KEY_PEM
) -> str:
    """
    Encrypt the password using RSA and return a base64-encoded string (JSEncrypt compatible).
    """
    # Remove leading/trailing whitespace, if present, and load the key.
    pubkey = RSA.import_key(public_key_pem.strip())
    cipher = PKCS1_v1_5.new(pubkey)
    encrypted_bytes = cipher.encrypt(plaintext_password.encode("utf-8"))
    # JSEncrypt returns base64, so we do too.
    encrypted_b64 = base64.b64encode(encrypted_bytes).decode("ascii")
    return encrypted_b64


def load_family_credentials() -> list[dict]:
    """(Legacy) Load family member credentials from environment variables."""
    family_size = int(os.getenv("FAMILY_SIZE", "0"))
    credentials = []
    for i in range(1, family_size + 1):
        member = {
            "name": os.getenv(f"FAMILY_MEMBER_{i}_NAME"),
            "username": os.getenv(f"FAMILY_MEMBER_{i}_USERNAME"),
            "password": os.getenv(f"FAMILY_MEMBER_{i}_PASSWORD"),
        }
        if all(member.values()):
            credentials.append(member)
    return credentials


def load_users() -> list[dict[str, str]]:
    """Load user data from a CSV file into a list of dictionaries."""
    home_dir = os.path.expanduser("~")
    csv_file_path = os.path.join(home_dir, "library_users.csv")

    user_list = []
    try:
        with open(csv_file_path, "r") as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                if len(row) == 3:
                    name, username, password = row
                    user_list.append(
                        {"name": name, "username": username, "password": password}
                    )
                else:
                    print(f"Skipping invalid row: {row}")
    except FileNotFoundError:
        print(f"Error: File not found at {csv_file_path}")
        return []
    except Exception as e:
        print(f"An error occurred: {e}")
        return []
    return user_list


@final
class ACTLibrariesLoansExtractor:
    def __init__(self, client: httpx.AsyncClient):
        """Initialize the tracker with Libraries ACT specific configuration."""
        self.base_url = "https://www.librarycatalogue.act.gov.au"
        self.initial_page_url = f"{self.base_url}/cgi-bin/spydus.exe/MSGTRN/OPAC/HOME"
        self.client = client

    async def login(self, username: str, password: str) -> str | Literal[False] | None:
        """Log into Libraries ACT website using RSA encryption for the password."""
        try:
            print("Getting initial landing page...")
            initial_page_response = await self.client.get(self.initial_page_url)
            login_page_soup = BeautifulSoup(initial_page_response.text, "html.parser")
            login_form = login_page_soup.find("form", id="frmLogin")
            if not login_form:
                print("Error: Login form (id='frmLogin') not found on the login page.")
                return False

            login_action_url = login_form["action"]
            if not login_action_url.startswith("http"):
                login_action_url = self.base_url + login_action_url

            # Gather all hidden form fields
            login_data = {}
            for input_tag in login_form.find_all("input", type="hidden"):
                if input_tag.get("name"):
                    login_data[input_tag.get("name")] = input_tag.get("value", "")

            # Find the RDT value (for redirect after login)
            rdt_input = login_form.find("input", {"name": "RDT"})
            if rdt_input:
                rdt_value = rdt_input.get("value", "")
            else:
                rdt_value = ""

            # Encrypt the password using RSA as done in the JS
            encrypted_password = encrypt_password_rsa(password)

            login_data.update(
                {"BRWLID": username, "BRWLPWD": encrypted_password, "RDT": rdt_value}
            )

            print(f"Attempting to POST to {login_action_url}")
            response = await self.client.post(
                login_action_url, data=login_data, follow_redirects=True
            )

            # HANDLE META REFRESH REDIRECT HERE
            # '<html><head><meta http-equiv="Refresh" content="0; url=https://www.librarycatalogue.act.gov.au/cgi-bin/spydus.exe/ENQ/OPAC/BRWENQ/150384532?QRY=%23150384532&QRYTEXT=My%20details&NRECS=999"></head></html>'
            soup = BeautifulSoup(response.text, "html.parser")
            meta_refresh = soup.find("meta", attrs={"http-equiv": "Refresh"})
            if meta_refresh:
                refresh_content = meta_refresh.get("content")
                if refresh_content:
                    # e.g. "0; url=https://..."
                    url_part = refresh_content.split("url=")[-1]
                    if url_part:
                        print(f"Following meta refresh redirect to {url_part}")
                        response = await self.client.get(
                            url_part, follow_redirects=True
                        )
                    else:
                        print("Meta refresh tag found, but no URL found.")
                        return False

            if (
                "Dashboard" in response.text
                or "My Account" in response.text
                or "Your details" in response.text
            ):
                print(
                    f"Logged in successfully for {username}. Current URL: {response.url}"
                )
                return response.url

            print(
                f"Login failed for {username}. Response content (truncated):\n{response.text[:1000]}..."
            )
            if "Invalid username or password" in response.text:
                print("Reason: Invalid username or password.")
            return False

        except Exception as e:
            print(f"Login failed for {username}: {e}")
            return False

    async def get_loans(self, dash_url: str) -> list[dict[str, str]]:
        """Extract active loans from the loans page."""
        try:
            print(f"Getting dashboard page: {dash_url}")
            dashboard_response = await self.client.get(dash_url)
            dashboard_soup = BeautifulSoup(dashboard_response.text, "html.parser")

            print("Loaded dashboard.")

            loans_link_element = None
            tab_myaccount_body = dashboard_soup.find(id="tabMYACCOUNT-body")
            if tab_myaccount_body:
                for link in tab_myaccount_body.find_all("a"):
                    if "Current loans" in link.get_text(strip=True):
                        loans_link_element = link
                        break

            if not loans_link_element:
                print("Couldn't find 'Current loans' link on the dashboard!")
                return []

            loans_link = loans_link_element["href"]
            if not loans_link.startswith("http"):
                loans_link = self.base_url + loans_link

            print(f"Found loans_link: {loans_link}")

            loans_response = await self.client.get(loans_link)
            loans_soup = BeautifulSoup(loans_response.text, "html.parser")
            print("Loaded loans page.")

            loans_table = loans_soup.find("table")
            loans = []
            if loans_table:
                rows_to_process = []
                table_body = loans_table.find("tbody")
                if table_body:
                    rows_to_process = table_body.find_all("tr")
                else:
                    all_rows = loans_table.find_all("tr")
                    if len(all_rows) > 1:
                        rows_to_process = all_rows[1:]
                    elif len(all_rows) == 1 and all_rows[0].find("td"):
                        rows_to_process = all_rows
                    else:
                        print("No data rows found in the table body.")

                for row in rows_to_process:
                    cols = row.find_all("td")
                    if len(cols) >= 4:
                        img_tag = cols[1].find("img")
                        image_url = (
                            img_tag.get("data-imgurls")
                            or img_tag.get("longdesc")
                            or img_tag.get("src")
                            if img_tag
                            else None
                        )
                        title_element = cols[2].find("h3")
                        title = (
                            title_element.get_text(strip=True)
                            if title_element
                            else "Unknown Title"
                        )
                        metadata_div = (
                            title_element.find_next_sibling("div")
                            if title_element
                            else None
                        )
                        metadata = (
                            metadata_div.get_text(strip=True) if metadata_div else ""
                        )
                        due_date = cols[3].get_text(strip=True)
                        loan = {
                            "title": title,
                            "metadata": metadata,
                            "due_date": due_date,
                            "image_url": image_url,
                        }
                        # img_tag, image_url, title_element, title, metadata, due_date
                        # (<img alt="Thumbnail for The 91-storey treehouse" class="imgsc img-fluid d-block mx-auto" data-imgurls="https://secure.syndetics.com/index.aspx?isbn=9781743549926/mc.gif&amp;client=librariesact&amp;upc=&amp;oclc=998840879**" src="/docs/OPAC/images/loading.png" title="The 91-storey treehouse"/>,
                        # '/docs/OPAC/images/loading.png',
                        # None,
                        # 'Unknown Title',
                        # '',
                        # '02 Jul 2025')
                        loans.append(loan)
            else:
                print("No loans table found on the loans page.")

            return loans

        except Exception as e:
            print(f"Failed to fetch loans: {e}")
            return []


def loans_to_json(all_loans, output_file):
    with open(output_file, "w") as fp:
        json.dump(all_loans, fp, indent=4)


def generate_summary_html(all_loans: dict[str, list[dict[str, str]]], output_file: str):
    """Generate an HTML summary of all family members' loans."""
    rows = []
    for member, loans in all_loans.items():
        for loan in loans:
            rows.append(
                {
                    "Family Member": member,
                    "Title": loan["title"],
                    "Details": loan["metadata"],
                    "Due Date": loan["due_date"],
                }
            )

    df = pd.DataFrame(rows)
    if not df.empty:
        df["Due Date"] = pd.to_datetime(
            df["Due Date"], format="%d %b %Y", errors="coerce"
        )
        df = df.sort_values("Due Date")

    total_books_on_loan = len(df) if not df.empty else 0
    next_due_date = "No books due"
    if not df.empty and df["Due Date"].min() is not pd.NaT:
        next_due_date = df["Due Date"].min().strftime("%A, %B %d")

    html_table_content = ""
    if not df.empty:
        df_display = df.copy()
        df_display["Due Date"] = (
            df_display["Due Date"].dt.strftime("%d %b %Y").fillna("Unknown")
        )
        html_table_content = df_display.to_html(
            classes="table",
            index=False,
            escape=False,
            formatters={
                "Title": lambda x: f'<div class="book-title">{x}</div>',
                "Details": lambda x: f'<div class="book-details">{x}</div>',
            },
        )
    else:
        html_table_content = "<p>No loans found for any family members.</p>"

    html_content = f"""
    <html>
    <head>
        <title>Family Library Loans - Libraries ACT</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            table {{ border-collapse: collapse; width: 100%; margin-top: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
            th {{ background-color: #f2f2f2; }}
            tr:nth-child(even) {{ background-color: #f9f9f9; }}
            .due-soon {{ background-color: #ffe6e6; }}
            h1 {{ color: #333; }}
            .summary {{ margin: 20px 0; padding: 15px; background-color: #f8f9fa; border-radius: 5px; }}
            .book-title {{ font-weight: bold; }}
            .book-details {{ color: #666; font-size: 0.9em; }}
        </style>
    </head>
    <body>
        <h1>Family Library Loans Summary</h1>
        <div class="summary">
            <p>Total books on loan: {total_books_on_loan}</p>
            <p>Next due date: {next_due_date}</p>
        </div>
        {html_table_content}
        <p style="margin-top: 20px; color: #666;">Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M")}</p>
    </body>
    </html>
    """
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html_content)


async def get_member_loans(member: dict) -> tuple[str, list]:
    """Login and fetch loans for a single family member."""
    async with httpx.AsyncClient() as client:
        tracker = ACTLibrariesLoansExtractor(client)
        print(f"\n--- Checking loans for {member['name']} ---")
        login_success = await tracker.login(
            member["username"], member["password"]
        )
        if login_success:
            dash_url = login_success
            loans = await tracker.get_loans(dash_url)
            print(f"Found {len(loans)} loans for {member['name']}.")
            return member["name"], loans
        else:
            print(f"Failed to login for {member['name']}. Skipping loan retrieval.")
            return member["name"], []


async def main():
    family_credentials = load_users()
    if not family_credentials:
        print("No user credentials loaded. Please check your library_users.csv file.")
        return

    all_loans = {}
    tasks = [get_member_loans(member) for member in family_credentials]
    results = await asyncio.gather(*tasks)

    all_loans = {name: loans for name, loans in results if loans}

    if all_loans:
        generate_summary_html(all_loans, "library_loans_summary.html")
        loans_to_json(all_loans, "library_loans.json")
        print("\nSummary generated: library_loans_summary.html")
    else:
        print(
            "\nNo loans retrieved for any family members. HTML summary not generated."
        )


if __name__ == "__main__":
    asyncio.run(main())
