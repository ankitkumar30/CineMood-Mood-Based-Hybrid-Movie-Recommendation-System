import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def content_based_recommendations(movies_df, top_n=12):
    """
    Real Content-Based Filtering using TF-IDF + Cosine Similarity
    """
    if movies_df is None or len(movies_df) == 0:
        return []
    
    df = movies_df.copy()
    
    # Combine title + overview for better similarity
    df['combined'] = df['title'].fillna('') + " " + df['overview'].fillna('')
    
    # TF-IDF Vectorization (Real ML)
    tfidf = TfidfVectorizer(stop_words='english', max_features=5000)
    tfidf_matrix = tfidf.fit_transform(df['combined'])
    
    # Calculate cosine similarity between all movies
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    
    # For each movie, get average similarity with all other movies
    # (This gives us a "content richness" score)
    df['content_score'] = cosine_sim.mean(axis=1)
    
    # Sort by content score
    top = df.nlargest(top_n, 'content_score')
    
    return top[['id', 'title', 'poster_path', 'overview', 'content_score']].to_dict('records')