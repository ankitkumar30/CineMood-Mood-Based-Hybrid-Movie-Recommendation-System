import pandas as pd
import re
from content_based import content_based_recommendations
from collaborative import PRECOMPUTED_COLLAB
import requests

TMDB_API_KEY = "a2133ceed814565dd456f21b7e060c42"   # ← Put your TMDB API key here

def get_poster_path(tmdb_id):
    """Fetch poster_path from TMDB using tmdb_id"""
    if not tmdb_id:
        return ""
    try:
        url = f"https://api.themoviedb.org/3/movie/{tmdb_id}?api_key={TMDB_API_KEY}"
        response = requests.get(url, timeout=5)
        data = response.json()
        poster_path = data.get('poster_path', '')
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
        return ""
    except:
        return ""
    
def normalize_title(title):
    """Convert 'Godfather, The' → 'The Godfather'"""
    title = str(title)
    title = re.sub(r'\s*\(\d{4}\)', '', title).strip()
    match = re.match(r'(.+),\s*(The|A|An)$', title)
    if match:
        title = f"{match.group(2)} {match.group(1)}"
    return title

def extract_year(title):
    match = re.search(r'\((\d{4})\)', str(title))
    if match:
        return int(match.group(1))
    return None

def hybrid_recommendations(movies_df, mood=None, top_n=12):
    """
    Stable Hybrid + Poster Support
    """
    collab_recs = PRECOMPUTED_COLLAB.copy()

    if not collab_recs:
        return []

    final = pd.DataFrame(collab_recs)

    # Mood boost
    mood_boost = 1.0 if mood else 0.5
    final['final_score'] = final['collab_score'] * 0.75 + mood_boost * 0.25

    # Optional: Boost with content-based
    if movies_df is not None and len(movies_df) > 0:
        try:
            content_recs = content_based_recommendations(movies_df, top_n=15)
            if content_recs:
                content_ids = set(pd.DataFrame(content_recs)['id'].tolist())
                final.loc[final['id'].isin(content_ids), 'final_score'] += 0.15
        except:
            pass

    final = final.sort_values('final_score', ascending=False).head(top_n)

    # Build result with posters
    result = []
    for _, row in final.iterrows():
        raw_title = row.get('title', '')
        clean_title = normalize_title(raw_title)
        year = extract_year(raw_title)

        poster = row.get('poster_path', '')

        # Fetch poster if missing
        tmdb_id = row.get('tmdb_id')
        if tmdb_id and not poster:
            poster = get_poster_path(tmdb_id)

        result.append({
            'id': int(row['id']),
            'title': clean_title,
            'year': year,
            'poster_path': poster,
            'overview': row.get('overview', ''),
            'final_score': round(float(row['final_score']), 4)
        })

    return result