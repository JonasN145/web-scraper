# Web Scraper → CSV

A clean, polite web scraper that paginates through a site and exports structured
data to CSV. Ships with a working example against
[quotes.toscrape.com](https://quotes.toscrape.com), a sandbox built for scraping
practice, and is easy to adapt to other sites by editing the CSS selectors.

## Features
- Follows "next page" links automatically
- Configurable page limit and request delay (respectful scraping)
- Sets a User-Agent and handles HTTP errors
- Exports clean UTF-8 CSV

## Setup & usage
```bash
pip install -r requirements.txt

python scraper.py                    # all pages -> quotes.csv
python scraper.py -o out.csv --max 3 # first 3 pages
```

## Adapting to another site
Edit the CSS selectors in `scrape_page()` (`.quote`, `.text`, `.author`, …) to
match the target markup, and update `BASE_URL`.

## ⚠️ Note
Scrape responsibly: respect each site's `robots.txt` and terms of service, and
keep a reasonable request delay.
