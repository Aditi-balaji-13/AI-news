import requests
import feedparser
from dotenv import load_dotenv
import os

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def fetch_newsapi(category):
    url = f"https://newsapi.org/v2/top-headlines?category={category}&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    if response.status_code == 200:
        return [article['title'] for article in response.json().get('articles', [])]
    return []

def fetch_rss(feed_url):
    feed = feedparser.parse(feed_url)
    return [entry['title'] for entry in feed.entries]

def fetch_all_news(categories):
    news = {}
    for category, feed_url in categories.items():
        news[category] = fetch_rss(feed_url)
    return news