import feedparser
from html import unescape
from email.utils import parsedate_to_datetime

# RSS oficial de EL PAÍS – Clima y Medio Ambiente
FEED_URL = "https://feeds.elpais.com/mrss-s/list/ep/site/elpais.com/section/clima-y-medio-ambiente"

def _first_image(entry):
    media = entry.get("media_content") or entry.get("media_thumbnail")
    if isinstance(media, list) and media and "url" in media[0]:
        return media[0]["url"]
    summary = entry.get("summary", "")
    for token in ('src="', "src='"):
        if token in summary:
            start = summary.find(token) + len(token)
            end_q = '"' if token == 'src="' else "'"
            end = summary.find(end_q, start)
            if end > start:
                return summary[start:end]
    return None

def fetch_eco_news(limit=6):
    feed = feedparser.parse(FEED_URL)
    items = []
    for e in feed.entries[:limit]:
        items.append({
            "title": unescape(e.get("title", "")).strip(),
            "url": e.get("link"),
            "image": _first_image(e),
            "snippet": unescape(e.get("summary", "")).strip(),
            "source": "EL PAÍS – Clima y Medio Ambiente",
            "date": parsedate_to_datetime(e.get("published")) if e.get("published") else None,
        })
    return items
