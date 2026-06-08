from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from database import (
    create_tables, db_insert_user, db_get_user_by_email,
    db_insert_book, db_get_user_books, db_get_all_books, db_get_book
)
from auth import hash_password, verify_password, create_token, get_current_user
from ai_service import analyze_book

app = FastAPI(title="AI Book Analysis Platform")
create_tables()

class UserRegister(BaseModel):
    name: str
    email: str
    password: str
    role: str = "regular"

class UserLogin(BaseModel):
    email: str
    password: str

class BookSubmit(BaseModel):
    title: str
    description: str


@app.post("/register", status_code= 201)
def register(user:UserRegister):
       db_exist_user = db_get_user_by_email(user.email)

       if db_exist_user:
            raise HTTPException(
                 status_code= 400,
                 detail="email already exists"
            )



       hashed_password = hash_password(user.password) 

       db_insert_user(
            user.name ,
            user.email,
            hashed_password,
            user.role,
            
       )
       return {"message" : "User registered succesfully"}


@app.post("/login")
def login(user:UserLogin):
     
    db_user = db_get_user_by_email(
         user.email
    )
    if not db_user:
         raise HTTPException(status_code= 401 ,detail= "Invalid email or password")
    
    if not verify_password(
         user.password ,
         db_user["hashed_password"]
    ):
         raise HTTPException(status_code= 401 , detail= "Invalid email or password")
    
    token = create_token(
        db_user["email"] ,
        db_user["role"]
    )
    return {
         "Access_Token" : token ,
         "token_type" : "bearer"
    }     


@app.post("/books/analyze" , status_code= 201)
def analyze_and_save(book : BookSubmit , 
     current_user = Depends(get_current_user)):
     
     analysis = analyze_book(
          book.title ,
          book.description
     )
     db_insert_book(
          title=  book.title ,
          description=  book.description ,
          summary= analysis["summary"] ,
          sentiment = analysis["sentiment"] ,
          difficulty_level = analysis["difficulty_level"] ,
          target_audience = analysis["target_audience"] ,
          key_themes  = analysis["key_themes"] ,
          rating_prediction = analysis["rating_prediction"] ,
          user_email = current_user["sub"]

     )
     return analysis

@app.get("/books")
def get_my_books(current_user = Depends(get_current_user)):
    email = current_user["sub"] 
    books = db_get_user_books(email)

    return books
    



@app.get("/books/{book_id}")
def get_book(book_id : int  ,current_user = Depends(get_current_user)):
     book = db_get_book(book_id)
     if book is None:
          raise HTTPException(status_code=404 , detail= "book not found")
     if (
          book["user_email"] != current_user["sub"]
          and current_user["role"] != "admin"
     ):
          raise HTTPException(status_code= 403 , detail= "Access denied")
     return book

     
     
@app.get("/admin/books")
def get_all_books(current_user = Depends(get_current_user)):
     
     if (
          current_user["role"] != "admin"
     ):
          raise HTTPException(status_code=403 , detail= "Access denied")
     
     book = db_get_all_books()
     return book  

@app.get("/dashboard")
def dashboard(current_user = Depends(get_current_user)):
     
     books = db_get_user_books(current_user["sub"])
     total_book = len(books)
     if total_book == 0:
          average_rating = 0
     else:
          average_rating = (
               sum(book
               
               ["rating_prediction"]
                   for book in books
               
               )/ total_book
               
          )
     return {
               "total_books" : total_book ,
               "average_rating" : average_rating ,
               "books" : books
          } 




           

