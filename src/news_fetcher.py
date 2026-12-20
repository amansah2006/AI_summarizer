import urllib.parse
import feedparser
from bs4 import BeautifulSoup


def clean_html(raw_html: str) -> str:
    """Remove HTML tags from RSS summary text."""
    return BeautifulSoup(raw_html, "html.parser").get_text(separator=" ", strip=True)


def fetch_news(topic: str, max_articles: int = 5) -> list[dict]:
    """Fetch latest news articles for a given topic using Google News RSS."""
    encoded_topic = urllib.parse.quote(topic.strip())
    rss_url = f"https://news.google.com/rss/search?q={encoded_topic}&hl=en-IN&gl=IN&ceid=IN:en"

    feed = feedparser.parse(rss_url)
    if not feed.entries:
        raise RuntimeError(f"'{topic}' ke liye koi news nahi mili. Koi aur topic try karo.")

    articles = []
    for entry in feed.entries[:max_articles]:
        articles.append(
            {
                "title": entry.get("title", "No Title"),
                "link": entry.get("link", ""),
                "published": entry.get("published", "Unknown date"),
                "source": entry.get("source", {}).get("title", "Google News"),
                "snippet": clean_html(entry.get("summary", "")),
            }
        )
    return articles
