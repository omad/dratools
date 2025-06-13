#!/usr/bin/env uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "beautifulsoup4",
#     "requests",
#     "pandas",
#     "python-dotenv",
# ]
# ///

import csv
import os
from datetime import datetime
from typing import Literal

import pandas as pd
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv


class LibrariesACTTracker:
    def __init__(self):
        """Initialize the tracker with Libraries ACT specific configuration."""
        load_dotenv()
        self.base_url = "https://www.librarycatalogue.act.gov.au"
        # The initial page where the login link is found
        self.initial_page_url = f"{self.base_url}/cgi-bin/spydus.exe/MSGTRN/OPAC/HOME"
        self.session = requests.Session()

    def load_family_credentials(self) -> list[dict]:
        """Load family member credentials from environment variables."""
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

    def load_users(self) -> list[dict[str, str]]:
        """Load user data from a CSV file into a list of dictionaries.

        :return: user login details
        """
        home_dir = os.path.expanduser("~")
        csv_file_path = os.path.join(home_dir, "library_users.csv")

        user_list = []
        try:
            with open(csv_file_path, "r") as csvfile:
                reader = csv.reader(csvfile)
                for row in reader:
                    if (
                        len(row) == 3
                    ):  # Ensure each row has the expected number of columns
                        name, username, password = row
                        user_list.append(
                            {"name": name, "username": username, "password": password}
                        )
                    else:
                        print(
                            f"Skipping invalid row: {row}"
                        )  # Handle rows with unexpected number of columns
        except FileNotFoundError:
            print(f"Error: File not found at {csv_file_path}")
            return []
        except Exception as e:
            print(f"An error occurred: {e}")
            return []

        return user_list

    def login(self, username: str, password: str) -> str | Literal[False] | None:
        """Log into Libraries ACT website."""
        try:
            # 1. Get the initial landing page where the "Log in" link is
            print("Getting initial landing page...")
            initial_page_response = self.session.get(self.initial_page_url)
            login_page_soup = BeautifulSoup(initial_page_response.text, "html.parser")

            # 4. Find the login form (based on id="frmLogin" from JS xpath) and its action URL
            login_form = login_page_soup.find("form", id="frmLogin")
            if not login_form:
                print("Error: Login form (id='frmLogin') not found on the login page.")
                return False

            login_action_url = login_form["action"]
            if not login_action_url.startswith("http"):
                login_action_url = self.base_url + login_action_url

            # 5. Extract all hidden input fields from the form
            login_data = {}
            for input_tag in login_form.find_all("input", type="hidden"):
                if input_tag.get("name"): # Ensure name attribute exists
                    login_data[input_tag.get("name")] = input_tag.get("value", "")

            # Add username and password to the data payload
            login_data["user_name"] = username
            login_data["user_password"] = password

            print(f"Attempting to POST to {login_action_url}")
            # 6. Post the login data. allow_redirects=True to follow the post-login redirect.
            response = self.session.post(
                login_action_url,
                data=login_data,
                allow_redirects=True
            )
            # Ugh, WTF, the form is getting read by some Javascript, which is encrypting the password
            # {
            #     "BRWLID": "X2004795593",
            #     "BRWLPWD": "",
            #     "RDT": "/cgi-bin/spydus.exe/PGM/OPAC/CCOPT/LB/1?ISGLB=0"
            # }
            #
            # See https://www.librarycatalogue.act.gov.au/docs/OPAC/js/login.js
            # and: https://www.librarycatalogue.act.gov.au/docs/OPAC/js/encrypt.js

            # 7. Check if login was successful by inspecting the content or final URL
            # The JS session shows navigation to a dashboard-like page.
            # Check for common indicators of a successful login/dashboard page.
            if "Dashboard" in response.text or "My Account" in response.text or "Your details" in response.text:
                print(f"Logged in successfully for {username}. Current URL: {response.url}")
                # The final URL after redirects should be the dashboard URL
                return response.url
            else:
                print(f"Login failed for {username}. Response content (truncated):\n{response.text[:1000]}...")
                if "Invalid username or password" in response.text: # Common error message
                    print("Reason: Invalid username or password.")
                return False

        except Exception as e:
            print(f"Login failed for {username}: {e}")
            return False

    def get_loans(self, dash_url: str) -> list[dict[str, str]]:
        """Extract active loans from the loans page."""
        try:
            # First, get the dashboard page (which is `dash_url` after login)
            print(f"Getting dashboard page: {dash_url}")
            dashboard_response = self.session.get(dash_url)
            dashboard_soup = BeautifulSoup(dashboard_response.text, "html.parser")

            print("Loaded dashboard.")

            # Find the "Current loans" link element.
            # Based on JS, it's inside #tabMYACCOUNT-body and contains text like "Current loans".
            loans_link_element = None
            tab_myaccount_body = dashboard_soup.find(id="tabMYACCOUNT-body")
            if tab_myaccount_body:
                # Iterate through all 'a' tags within the specified div
                for link in tab_myaccount_body.find_all("a"):
                    # Check if the link's text content contains "Current loans"
                    if "Current loans" in link.get_text(strip=True):
                        loans_link_element = link
                        break

            if not loans_link_element:
                print("Couldn't find 'Current loans' link on the dashboard!")
                return []

            loans_link = loans_link_element["href"]

            # Ensure the loans link is absolute
            if not loans_link.startswith("http"):
                loans_link = self.base_url + loans_link

            print(f"Found loans_link: {loans_link}")

            # Get the loans page
            loans_response = self.session.get(loans_link)
            loans_soup = BeautifulSoup(loans_response.text, "html.parser")

            print("Loaded loans page.")
            # Find the loans table - assuming it's still the main table on the page
            loans_table = loans_soup.find("table")
            loans = []

            if loans_table:
                # Determine rows to process, skipping header if present in <thead> or first <tr>
                rows_to_process = []
                table_body = loans_table.find("tbody")
                if table_body:
                    rows_to_process = table_body.find_all("tr")
                else:
                    # If no tbody, assume first row is header and skip it
                    all_rows = loans_table.find_all("tr")
                    if len(all_rows) > 1:
                        rows_to_process = all_rows[1:]
                    elif len(all_rows) == 1 and all_rows[0].find("td"): # If only one row and it has 'td', it's data.
                        rows_to_process = all_rows
                    else: # Only one row with 'th' or empty, consider it header or empty.
                        print("No data rows found in the table body.")


                for row in rows_to_process:
                    cols = row.find_all("td")
                    if len(cols) >= 4: # Expected at least 4 columns for image, title, metadata, due date
                        # Image is in the second column (cols[1])
                        img_tag = cols[1].find("img")
                        # Prioritize 'longdesc' then 'src' for image URL
                        image_url = img_tag.get("longdesc") or img_tag.get("src") if img_tag else None

                        # Title and metadata are in the third column (cols[2])
                        title_element = cols[2].find("h2")
                        title = title_element.get_text(strip=True) if title_element else "Unknown Title"

                        # Author and publication info is in the div following the h2
                        metadata_div = title_element.find_next_sibling("div") if title_element else None
                        metadata = metadata_div.get_text(strip=True) if metadata_div else ""

                        # Due date is in the fourth column (cols[3]), in format "06 Feb 2025"
                        due_date = cols[3].get_text(strip=True)

                        loan = {
                            "title": title,
                            "metadata": metadata,
                            "due_date": due_date,
                            "image_url": image_url,
                        }
                        loans.append(loan)
                    # else:
                    #     print(f"Skipping row with insufficient columns: {len(cols)}")
            else:
                print("No loans table found on the loans page.")

            return loans

        except Exception as e:
            print(f"Failed to fetch loans: {e}")
            return []

    def generate_summary_html(
        self, all_loans: dict[str, list[dict[str, str]]], output_file: str
    ):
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
            # Attempt to parse date, handle errors. If parsing fails, original string is kept.
            # Using errors='coerce' will turn unparseable dates into NaT (Not a Time).
            df["Due Date"] = pd.to_datetime(df["Due Date"], format="%d %b %Y", errors='coerce')
            df = df.sort_values("Due Date")

        # Calculate summary statistics
        total_books_on_loan = len(df) if not df.empty else 0
        next_due_date = "No books due"
        if not df.empty and df["Due Date"].min() is not pd.NaT:
            next_due_date = df["Due Date"].min().strftime("%A, %B %d")

        html_table_content = ""
        if not df.empty:
            # Reformat 'Due Date' for display if it's a datetime object
            df_display = df.copy()
            df_display["Due Date"] = df_display["Due Date"].dt.strftime("%d %b %Y").fillna('Unknown') # Format back for display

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


def main():
    # Initialize tracker
    tracker = LibrariesACTTracker()

    # Load credentials
    family_credentials = tracker.load_users()
    if not family_credentials:
        print("No user credentials loaded. Please check your library_users.csv file.")
        return

    # Track loans for each family member
    all_loans = {}
    for member in family_credentials:
        print(f"\n--- Checking loans for {member['name']} ---")
        login_success = tracker.login(member["username"], member["password"])
        if login_success:
            dash_url = login_success
            loans = tracker.get_loans(dash_url)
            all_loans[member["name"]] = loans
            print(f"Found {len(loans)} loans for {member['name']}.")
            tracker.session.cookies.clear()  # Clear session cookies for the next user
        else:
            print(f"Failed to login for {member['name']}. Skipping loan retrieval.")

    # Generate summary
    if all_loans:
        tracker.generate_summary_html(all_loans, "library_loans_summary.html")
        print("\nSummary generated: library_loans_summary.html")
    else:
        print("\nNo loans retrieved for any family members. HTML summary not generated.")


if __name__ == "__main__":
    main()