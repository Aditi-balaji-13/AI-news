from config import CATEGORIES, SUMMARIZATION_PROMPT
from fetcher import fetch_all_news
from summarizer import summarize_all
from publisher import publish_to_wordpress
from tts_html import generate_html

def main():
    news = fetch_all_news(CATEGORIES)
    summaries = summarize_all(news, SUMMARIZATION_PROMPT)
    html_file = generate_html(summaries)
    content = "\n".join([f"<h2>{cat}</h2><p>{text}</p>" for cat, text in summaries.items()])
    publish_to_wordpress("Daily News Briefing", content)
    print(f"Briefing saved to {html_file}")

if __name__ == "__main__":
    main()