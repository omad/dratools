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
        self.login_url = f"{self.base_url}/cgi-bin/spydus.exe/MSGTRN/WPAC/LOGINB"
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
            return None  # or raise the exception, depending on desired behavior
        except Exception as e:
            print(f"An error occurred: {e}")
            return None

        return user_list

    def login(self, username: str, password: str) -> str | Literal[False] | None:
        """Log into Libraries ACT website."""
        try:
            # Get the login page first to get any necessary tokens
            login_page = self.session.get(self.login_url)
            login_soup = BeautifulSoup(login_page.text, "html.parser")

            # Find the RDT hidden input value
            rdt_input = login_soup.find("input", {"name": "RDT"}).get("value")

            # Construct login data based on the form fields
            login_data = {"BRWLID": username, "BRWLPWD": password, "RDT": rdt_input}

            # Post to the login action URL
            response = self.session.post(
                f"{self.base_url}/cgi-bin/spydus.exe/PGM/WPAC/CCOPT/LB/2",
                data=login_data,
            )

            # Check if login was successful
            # The response includes a meta http-equiv Refresh redirection
            # Which if we're lucky we won't need to follow
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, "html.parser")
                # skip "0; url="
                dash_url = soup.find("meta").get("content")[7:]
                print(f"Logged in: {response.text}")
                return dash_url

        except Exception as e:
            print(f"Login failed: {e}")
            return False

    def get_loans(self, dash_url: str) -> list[dict[str, str]]:
        """Extract active loans from the loans page."""
        try:
            # First get the dashboard page to find the loans link
            dashboard_response = self.session.get(dash_url)
            dashboard_soup = BeautifulSoup(dashboard_response.text, "html.parser")

            print("Loaded dashboard")

            # Find the Current loans link
            loans_link = None
            for link in dashboard_soup.find_all("a"):
                if "Current loans" in link.text:
                    loans_link = link["href"]
                    break

            if not loans_link:
                print("Couldn't find loans_link!")
                return []

            # Get the loans page
            if not loans_link.startswith("http"):
                loans_link = self.base_url + loans_link

            print(f"Found loans_link: {loans_link}")

            loans_response = self.session.get(loans_link)
            loans_soup = BeautifulSoup(loans_response.text, "html.parser")

            print("Loaded loans page")
            # Find the loans table - there's only one table on the page
            loans_table = loans_soup.find("table")
            loans = []

            if loans_table:
                for row in loans_table.find_all("tr")[1:]:  # Skip header row
                    cols = row.find_all("td")
                    if len(cols) >= 3:
                        # Image is in the second column
                        # But use the longdesc instead of the src, for some reason
                        image_url = (
                            cols[1].find("img")["longdesc"]
                            if cols[1].find("img")
                            else None
                        )

                        # Title and metadata are in the third column
                        title_element = cols[2].find("h2")
                        title = (
                            title_element.get_text(strip=True)
                            if title_element
                            else "Unknown Title"
                        )

                        # Author and publication info is in the div following the h2
                        # TODO: Author and pubyear are concatted together
                        metadata_div = (
                            title_element.find_next_sibling("div")
                            if title_element
                            else None
                        )
                        metadata = (
                            metadata_div.get_text(strip=True) if metadata_div else ""
                        )

                        # Due date is in the fourth column, in format "06 Feb 2025"
                        due_date = (
                            cols[3].get_text(strip=True) if len(cols) > 3 else "Unknown"
                        )

                        loan = {
                            "title": title,
                            "metadata": metadata,
                            "due_date": due_date,
                            "image_url": image_url,
                        }
                        loans.append(loan)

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
            df["Due Date"] = pd.to_datetime(df["Due Date"], format="%d %b %Y")
            df = df.sort_values("Due Date")

        html_content = """
        <html>
        <head>
            <title>Family Library Loans - Libraries ACT</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; }
                table { border-collapse: collapse; width: 100%; margin-top: 20px; }
                th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
                th { background-color: #f2f2f2; }
                tr:nth-child(even) { background-color: #f9f9f9; }
                .due-soon { background-color: #ffe6e6; }
                h1 { color: #333; }
                .summary { margin: 20px 0; padding: 15px; background-color: #f8f9fa; border-radius: 5px; }
                .book-title { font-weight: bold; }
                .book-details { color: #666; font-size: 0.9em; }
            </style>
        </head>
        """ + """
        <body>
            <h1>Family Library Loans Summary</h1>
            <div class="summary">
                <p>Total books on loan: {}</p>
                <p>Next due date: {}</p>
            </div>
            {}
            <p style="margin-top: 20px; color: #666;">Generated on: {}</p>
        </body>
        </html>
        """.format(
            len(df) if not df.empty else 0,
            df["Due Date"].min().strftime("%A, %B %d")
            if not df.empty
            else "No books due",
            df.to_html(
                classes="table",
                index=False,
                escape=False,
                formatters={
                    "Title": lambda x: f'<div class="book-title">{x}</div>',
                    "Details": lambda x: f'<div class="book-details">{x}</div>',
                },
            ),
            datetime.now().strftime("%Y-%m-%d %H:%M"),
        )

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html_content)


def main():
    # Initialize tracker
    tracker = LibrariesACTTracker()

    # Load credentials
    family_credentials = tracker.load_users()

    # Track loans for each family member
    all_loans = {}
    for member in family_credentials:
        print(f"Checking loans for {member['name']}...")
        login = tracker.login(member["username"], member["password"])
        if login:
            dash_url = login
            loans = tracker.get_loans(dash_url)
            all_loans[member["name"]] = loans
            tracker.session.cookies.clear()  # Clear session for next login
        else:
            print(f"Failed to login for {member['name']}")

    # Generate summary
    if all_loans:
        tracker.generate_summary_html(all_loans, "library_loans_summary.html")
        print("Summary generated: library_loans_summary.html")


if __name__ == "__main__":
    main()
