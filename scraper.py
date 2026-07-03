#!/usr/bin/env python3
"""Small, configurable web scraper that exports results to CSV.

By default it scrapes https://quotes.toscrape.com — a sandbox site built for
scraping practice — collecting quotes, authors and tags across all pages.

Usage:
    python scraper.py                       # scrape all pages -> quotes.csv
    python scraper.py -o out.csv --max 3    # first 3 pages only
"""
import argparse
import csv
import time

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"


def scrape_page(url):
    """Return (rows, next_page_url) for a single listing page."""
    response = requests.get(url, timeout=10,
                            headers={"User-Agent": "portfolio-scraper/1.0"})
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    rows = []
    for card in soup.select(".quote"):
        rows.append({
            "text": card.select_one(".text").get_text(strip=True),
            "author": card.select_one(".author").get_text(strip=True),
            "tags": ", ".join(t.get_text(strip=True) for t in card.select(".tag")),
        })

    next_link = soup.select_one("li.next > a")
    next_url = BASE_URL + next_link["href"] if next_link else None
    return rows, next_url


def main():
    parser = argparse.ArgumentParser(description="Scrape quotes to a CSV file.")
    parser.add_argument("-o", "--output", default="quotes.csv", help="Output CSV path")
    parser.add_argument("--max", type=int, default=0,
                        help="Maximum number of pages (0 = all)")
    parser.add_argument("--delay", type=float, default=0.5,
                        help="Delay between requests, seconds (be polite)")
    args = parser.parse_args()

    all_rows, url, page = [], BASE_URL, 0
    while url:
        page += 1
        print(f"Scraping page {page} …")
        rows, url = scrape_page(url)
        all_rows.extend(rows)
        if args.max and page >= args.max:
            break
        time.sleep(args.delay)

    with open(args.output, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["text", "author", "tags"])
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"\nDone — {len(all_rows)} rows written to {args.output}")


if __name__ == "__main__":
    main()
