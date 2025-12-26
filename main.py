import argparse
import json
from scrapers.g2_scraper import scrape_g2
from scrapers.capterra_scraper import scrape_capterra
from scrapers.trustpilot_scraper import scrape_trustpilot
from utils.validators import validate_source

def main():
    parser = argparse.ArgumentParser(description="Pulse Review Scraper")
    parser.add_argument("--company", required=True)
    parser.add_argument("--start_date", required=True)
    parser.add_argument("--end_date", required=True)
    parser.add_argument("--source", required=True)

    args = parser.parse_args()
    validate_source(args.source)

    if args.source == "g2":
        reviews = scrape_g2(args.company, args.start_date, args.end_date)
    elif args.source == "capterra":
        reviews = scrape_capterra(args.company, args.start_date, args.end_date)
    else:
        reviews = scrape_trustpilot(args.company, args.start_date, args.end_date)

    with open("output/sample_reviews.json", "w") as f:
        json.dump(reviews, f, indent=2)

    print(f"✅ Saved {len(reviews)} reviews")

if __name__ == "__main__":
    main()
