from fastapi import FastAPI
from dotenv import load_dotenv
import os
app = FastAPI()

load_dotenv()


api_key = os.getenv('OPENAI_API_KEY')

print(api_key)

@app.get("/")
async def root():
    return {"message": "Hello World"}

    
# @app.post("/ask")
# async def askQuestion(question:str):
    



