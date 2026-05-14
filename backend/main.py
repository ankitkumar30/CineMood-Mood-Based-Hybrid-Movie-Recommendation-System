from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from hybrid import hybrid_recommendations
import pandas as pd
import requests

app = FastAPI(title="CineMood Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TMDB_API_KEY = "a2133ceed814565dd456f21b7e060c42"

def get_movies_df():
    try:
        url = f"https://api.themoviedb.org/3/movie/popular?api_key={TMDB_API_KEY}&language=en-US&page=1"
        response = requests.get(url)
        data = response.json()
        return pd.DataFrame(data['results'])
    except:
        return pd.DataFrame()

@app.get("/")
def home():
    return {"message": "CineMood Backend is Running"}

@app.get("/recommend")
def recommend(mood: str = None):
    movies_df = get_movies_df()
    recommendations = hybrid_recommendations(movies_df, mood=mood, top_n=12)
    return {
        "mood": mood,
        "total_results": len(recommendations),
        "recommendations": recommendations
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)