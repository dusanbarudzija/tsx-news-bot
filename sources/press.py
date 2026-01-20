# press.py
import logging
import feedparser

RSS_FEEDS = {
    "BNN": "https://www.bnnbloomberg.ca/feed",
    "Globe": "https://www.theglobeandmail.com/feeds/business/",
    "CEO" : "https://ceo.ca/content/news",
    "Yahoo": "https://ca.finance.yahoo.com/topic/news/",
    "Stockhouse" : "https://stockhouse.com/news"
}

KEYWORDS = [
    "earnings", "guidance", "acquires", "merger",
    "oil", "energy", "TSX", "Discovers", "Confirms multiple targets", 
    "High-Grade", "Strong Initial"
]

seen = set()

def check_press():

    
    """Check RSS feeds for new matching headlines and return alerts."""
    alerts = []
    
    for name, url in RSS_FEEDS.items():
        feed = feedparser.parse(url)
        for entry in feed.entries[:5]:
            title = entry.title.strip()
            if title not in seen:
                seen.add(title)
                if any(k.lower() in title.lower() for k in KEYWORDS):
                    alerts.append(f"[{name}] {title}")
    return alerts