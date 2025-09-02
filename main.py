
import ollama
from crawl4ai import *
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

EMBEDDING_MODEL = 'dengcao/Qwen3-Embedding-0.6B:F16'

def get_embedding(text: str):
    try:
        response = ollama.embeddings(
            model=EMBEDDING_MODEL,
            prompt=text
        )
        return response['embedding']
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

class ScrapeRequest(BaseModel):
    req_url : str

@app.get("/")
def health():
    return{"HELLO WORLD"}


@app.post('/scrape')
async def scrape(request : ScrapeRequest):
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
        url= request.req_url
        )
        
        print(result.markdown)
        #generate embeddings
        embedding = get_embedding(result.markdown)
        
        return {
            "embeddings" : embedding
        }

