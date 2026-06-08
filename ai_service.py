from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = MODEL = "llama-3.3-70b-versatile"


def call_ai(system_prompt , user_message):
    response = client.chat.completions.create(
    model= MODEL ,
    messages= [
        {"role" : "system" , "content" : system_prompt} ,
        {"role" : "user" , "content" : user_message}
    ]   
    )
    return response.choices[0].message.content

def get_summary(title , description):
    summary = call_ai(
        "you are a professional book analyst . write a 2-3 sentence summary of the book" ,
        f"Title : {title}\n Description : {description}"
    )
    return summary

def get_sentiment(description):
    sentiment = call_ai(
        "Analyze the book  description and Reply with only one word  : Positive , negative , neutral",
        description
    ) 
    return sentiment


def get_difficulty_level(description):
    level = call_ai(
        "classify the description and identify the difficulty level reply with only one word : Beginner, intermediate , Advanced",
        description
    )
    return level

def get_key_themes(title, description):
    import json
    raw = call_ai(
        """Extract 4-5 key themes from this book.
You must return ONLY a JSON array. Nothing else.
No explanation. No markdown. No backticks.
Example of correct output: ["habits", "productivity", "psychology"]
Example of wrong output: Here are the themes: ["habits"]""",
        f"Title: {title}\nDescription: {description}"
    )
    try:
        
        raw = raw.strip().replace("```json", "").replace("```", "").strip()
        return json.loads(raw)
    except:
        return ["general", "nonfiction"]




def get_rating_prediction(description):
    rating = call_ai(
        "give a rating behalf of on the description Give rating from 1.0 to 5.0 Reply with onlt a number like 4.0" ,
        description
    )
    try : 
        return float(rating.strip())
    except:
        return 4.0


def get_target_audience(title, description):
    return call_ai(
        "In one sentence, describe who this book is best suited for.",
        f"Book: {title}\nDescription: {description}"
    )



def analyze_book(title , description):
    return {
        "title" : title ,
        "summary" : get_summary(title ,description) ,
        "sentiment" : get_sentiment(description).strip() ,
        "difficulty_level" : get_difficulty_level(description).strip() ,
        "target_audience" : get_target_audience(title , description) ,
        "key_themes" : get_key_themes(title , description) ,
        "rating_prediction" : get_rating_prediction(description)
    }

