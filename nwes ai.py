import requests
import xml.etree.ElementTree as ET
import pyttsx3
from datetime import datetime

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 200)  # Speed of speech
    engine.setProperty('volume', 1.0)
    engine.say(text)
    engine.runAndWait()

def format_date(pub_date):
    try:
        dt = datetime.strptime(pub_date, '%a, %d %b %Y %H:%M:%S %Z')
        return dt.strftime('%A, %d %B %Y at %I:%M %p')  # Eg: Saturday, 14 June 2025 at 05:32 PM
    except:
        return pub_date  # fallback

def fetch_and_read_news():
    url = "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en"
    try:
        response = requests.get(url)
        response.raise_for_status()

        root = ET.fromstring(response.content)
        items = root.findall(".//item")

        print("\n🧠 AI NEWS READER: Top Global Headlines with Date and Time\n")
        speak("Here are the top global news headlines with date and time.")

        for i, item in enumerate(items[:10], 1):
            title = item.find("title").text
            link = item.find("link").text
            pub_date = item.find("pubDate").text if item.find("pubDate") is not None else "Unknown date"
            formatted_date = format_date(pub_date)

            print(f"{i}. {title}")
            print(f"   🗓️ Published on: {formatted_date}")
            print(f"   🔗 {link}\n")

            speak(f"Headline {i}: {title}")
            speak(f"Published on {formatted_date}")

    except Exception as e:
        print("❌ Failed to fetch or read news:", str(e))
        speak("Sorry, I could not fetch the news at the moment.")

if __name__ == "__main__":
    fetch_and_read_news()
