from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = MODEL = "llama-3.3-70b-versatile"


def call_ai(system_prompt, user_message):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ]
    )
    return response.choices[0].message.content


def get_summary(title, description):
    return call_ai(
        "You are a professional book analyst. Write a clear 2-3 sentence summary of the book.",
        f"Book: {title}\nDescription: {description}"
    )


def get_sentiment(description):
    return call_ai(
        "Analyze the overall tone of this book description. Reply with only one word: POSITIVE, NEGATIVE, or NEUTRAL",
        description
    )


def get_difficulty_level(description):
    return call_ai(
        "Based on the book description, classify the reading difficulty. Reply with only one word: Beginner, Intermediate, or Advanced",
        description
    )


def get_target_audience(title, description):
    return call_ai(
        "In one sentence, describe who this book is best suited for.",
        f"Book: {title}\nDescription: {description}"
    )


def get_key_themes(title, description):
    raw = call_ai(
        """Extract 4-5 key themes from this book.
Return ONLY a JSON array of strings like this:
["theme1", "theme2", "theme3", "theme4"]
No explanation. No markdown. Just the JSON array.""",
        f"Book: {title}\nDescription: {description}"
    )
    try:
        return json.loads(raw)
    except:
        return ["general", "nonfiction"]


def get_rating_prediction(description):
    raw = call_ai(
        "Predict a reader rating for this book from 1.0 to 5.0 based on the description. Reply with only a number like 4.5",
        description
    )
    try:
        return float(raw.strip())
    except:
        return 4.0


def analyze_book(title, description):
    return {
        "title": title,
        "summary": get_summary(title, description),
        "sentiment": get_sentiment(description).strip(),
        "difficulty_level": get_difficulty_level(description).strip(),
        "target_audience": get_target_audience(title, description),
        "key_themes": get_key_themes(title, description),
        "rating_prediction": get_rating_prediction(description)
    }