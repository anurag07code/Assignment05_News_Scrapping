from flask import Flask, render_template
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd

app = Flask(__name__)

import feedparser

def get_google_news():
    # This URL is the official RSS feed for Top Stories in Indonesia (English)
    rss_url = 'https://news.google.com/rss?hl=en-ID&gl=ID&ceid=ID:en'
    
    try:
        # Feedparser handles the headers and the 'parsing' for us
        feed = feedparser.parse(rss_url)
        news_list = []

        for entry in feed.entries[:20]:  # Get top 20 stories
            news_list.append({
                'source': entry.source.get('title', 'Google News'),
                'title': entry.title,
                'timedate': entry.published,
                'link': entry.link
            })
            
        return news_list
    except Exception as e:
        print(f"Error fetching RSS feed: {e}")
        return []

@app.route('/')
def index():
    data = get_google_news()
    # Optional: Save to CSV every time page is loaded
    if data:
        df = pd.DataFrame(data)
        df.to_csv('scraped_news.csv', index=False)
    
    return render_template('index.html', news=data)

if __name__ == '__main__':
    app.run(debug=True)