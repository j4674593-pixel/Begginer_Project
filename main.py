from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from ai_service import analyze_book, get_summary, get_sentiment , call_ai

app = FastAPI(
    title="AI Book Analyzer API",
    description="Analyze any book using AI",
    version="1.0"
)


# --- Models ---
class BookRequest(BaseModel):
    title: str
    description: str


class QuickSentimentRequest(BaseModel):
    text: str

class CompareRequest(BaseModel):
    book1_title: str
    book1_description: str
    book2_title: str
    book2_description: str
    goal: str 



# --- Endpoints ---
  # what the user wants to achieve


@app.post("/compare")
def compare_books(request: CompareRequest):
    if len(request.book1_description) < 20 or len(request.book2_description) < 20:
        raise HTTPException(
            status_code=400,
            detail="Each description must be at least 20 characters"
        )
    try:
        comparison = call_ai(
            """You are an expert book advisor. Compare two books and recommend 
            which one better suits the user's goal. Structure your response as:
            RECOMMENDED: [book title]
            REASON: [2-3 sentences explaining why]
            ALTERNATIVE: [one sentence about when to read the other book instead]""",
            f"""Goal: {request.goal}

Book 1: {request.book1_title}
{request.book1_description}

Book 2: {request.book2_title}
{request.book2_description}"""
        )
        return {
            "goal": request.goal,
            "book1": request.book1_title,
            "book2": request.book2_title,
            "recommendation": comparison
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI error: {str(e)}")




@app.get("/")
def home():
    return {
        "message": "Welcome to AI Book Analyzer API",
        "endpoints": [
            "POST /analyze — full book analysis",
            "POST /quick-summary — just the summary",
            "POST /quick-sentiment — just the sentiment",
        ]
    }


@app.post("/analyze")
def analyze(request: BookRequest):
    if len(request.description) < 20:
        raise HTTPException(
            status_code=400,
            detail="Description too short. Please provide at least 20 characters."
        )
    try:
        result = analyze_book(request.title, request.description)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI error: {str(e)}")


@app.post("/quick-summary")
def quick_summary(request: BookRequest):
    try:
        summary = get_summary(request.title, request.description)
        return {"title": request.title, "summary": summary}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI error: {str(e)}")


@app.post("/quick-sentiment")
def quick_sentiment(request: QuickSentimentRequest):
    try:
        sentiment = get_sentiment(request.text)
        return {"text": request.text, "sentiment": sentiment.strip()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI error: {str(e)}")