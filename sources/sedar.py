import requests
from bs4 import BeautifulSoup
import logging

# Example: track a company ticker / name
COMPANIES = ["ABC Mining Corp", "XYZ Resources"]

# Keep track of seen filings
seen_filings = set()

def check_sedar():
    base_url = "https://www.sedarplus.ca/filings/searchFormPc_en.htm"  # Example SEDAR+
    for company in COMPANIES:
        # This is a placeholder; normally you'd use SEDAR search or scraping
        # For testing, let's simulate with a dummy list
        dummy_filings = [f"{company} - Material Change Report"]
        for filing in dummy_filings:
            if filing not in seen_filings:
                seen_filings.add(filing)
                logging.info(f"🚨 SEDAR filing detected: {filing}")
