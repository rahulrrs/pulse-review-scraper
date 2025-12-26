import requests
from bs4 import BeautifulSoup
from datetime import datetime
from utils.date_utils import parse_date, in_range

HEADERS = {"User-Agent": "Mozilla/5.0"}

def scrape_trustpilot(company, start_date, end_date):
    results = []
    page = 1
    start = parse_date(start_date)
    end = parse_date(end_date)

    while True:
        url = f"https://www.trustpilot.com/review/{company}.com?page={page}"
        r = requests.get(url, headers=HEADERS)

        if r.status_code != 200:
            break

        soup = BeautifulSoup(r.text, "html.parser")
        reviews = soup.select("article")

        if not reviews:
            break

        for review in reviews:
            try:
                date_text = review.select_one("time")["datetime"][:10]
                review_date = datetime.fromisoformat(date_text)

                if review_date < start:
                    return results

                if in_range(review_date, start, end):
                    results.append({
                        "title": review.select_one("h2").get_text(strip=True),
                        "review": review.select_one("p").get_text(strip=True),
                        "date": review_date.strftime("%Y-%m-%d"),
                        "rating": review.select_one("div[data-service-review-rating]")["data-service-review-rating"],
                        "source": "Trustpilot"
                    })
            except Exception:
                continue

        page += 1

    return results
