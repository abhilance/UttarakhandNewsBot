import tweepy
import time
import requests

# ==============================
# 1. Twitter Authentication (v2)
# ==============================
API_KEY = "ZfJUyOgQoQSzBGX2mfpOoVMQB"
API_KEY_SECRET = "pq5SQLGv75X09Womod5qVrtETywwhT7j8lLEpNrmNuRRSsA41U"
ACCESS_TOKEN = "1646841247213010945-as9syoFHdpRlTk3b1BLggZn3oh5WcJ"
ACCESS_TOKEN_SECRET = "o8FDlW2DZkZyTVjvRb3P2nt7RG9nFGMCK5p2pkhZLoeHK"
BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAFXq3wEAAAAA%2B6XrOsOJjbi8hekhGfLfSYvgOHo%3DNXiHHm4TDCOmP0tfQpyZjB3EZehXq1obITy4HcFz40qii0tEGH"

client = tweepy.Client(
    bearer_token=BEARER_TOKEN,
    consumer_key=API_KEY,
    consumer_secret=API_KEY_SECRET,
    access_token=ACCESS_TOKEN,
    access_token_secret=ACCESS_TOKEN_SECRET
)

# ==============================
# 2. NewsAPI Config
# ==============================
NEWS_API_KEY = "9ea8bd5a654544aeaf215279a5a24be1"
NEWS_URL = f"https://newsapi.org/v2/everything?q=uttarakhand&language=en&sortBy=publishedAt&apiKey={NEWS_API_KEY}"

# To avoid duplicate tweets
posted_articles = set()

# ==============================
# 3. Function to Fetch News
# ==============================
def get_latest_news():
    response = requests.get(NEWS_URL)
    if response.status_code != 200:
        print("⚠️ Error fetching news:", response.text)
        return []

    data = response.json()
    articles = data.get("articles", [])
    news_list = []

    for article in articles[:5]:  # get top 5
        title = article["title"]
        url = article["url"]
        tweet = f"{title} {url}"
        if url not in posted_articles and len(tweet) <= 280:
            news_list.append(tweet)
            posted_articles.add(url)
    return news_list

# ==============================
# 4. Tweet Loop (every 5 hours)
# ==============================
while True:
    news_items = get_latest_news()
    for news in news_items:
        try:
            client.create_tweet(text=news)   # ✅ v2 method
            print(f"✅ Tweeted: {news}")
            time.sleep(60)  # wait 1 min between tweets
        except Exception as e:
            print("⚠️ Error tweeting:", e)
    time.sleep(30)  # ✅ wait 5 hours



