from scraper import scrape_scholarships
from emailer import send_email

if __name__ == "__main__":
    results = scrape_scholarships()
    if results:
        send_email(results)
