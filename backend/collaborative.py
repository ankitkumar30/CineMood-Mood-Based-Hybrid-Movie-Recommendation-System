import pandas as pd
import numpy as np
from scipy.sparse import csr_matrix
from sklearn.neighbors import NearestNeighbors

print("Loading MovieLens data and building Collaborative Filtering model...")

try:
    ratings = pd.read_csv('ml-latest-small/ratings.csv')
    movies = pd.read_csv('ml-latest-small/movies.csv')
    links = pd.read_csv('ml-latest-small/links.csv')

    # Create movie title dictionary with INTEGER keys (Important Fix!)
    movie_titles = dict(zip(movies['movieId'].astype(int), movies['title']))
    movie_tmdb   = dict(zip(links['movieId'].astype(int), links['tmdbId']))

    print(f"Loaded {len(ratings)} ratings and {len(movies)} movies")

except Exception as e:
    print("Error loading data:", e)
    ratings = pd.DataFrame()
    movies = pd.DataFrame()
    movie_titles = {}
    movie_tmdb = {}

# ====================== create_X function (from notebook) ======================
def create_X(df):
    """
    Generates a sparse matrix from ratings dataframe.
    """
    M = df['userId'].nunique()
    N = df['movieId'].nunique()

    user_mapper = dict(zip(np.unique(df["userId"]), list(range(M))))
    movie_mapper = dict(zip(np.unique(df["movieId"]), list(range(N))))

    user_inv_mapper = dict(zip(list(range(M)), np.unique(df["userId"])))
    movie_inv_mapper = dict(zip(list(range(N)), np.unique(df["movieId"])))

    user_index = [user_mapper[i] for i in df['userId']]
    item_index = [movie_mapper[i] for i in df['movieId']]

    X = csr_matrix((df["rating"], (user_index, item_index)), shape=(M, N))

    return X, user_mapper, movie_mapper, user_inv_mapper, movie_inv_mapper


# Build the matrix and mappers (runs once when server starts)
if not ratings.empty:
    X, user_mapper, movie_mapper, user_inv_mapper, movie_inv_mapper = create_X(ratings)

    # Fit kNN model for Item-Item Collaborative Filtering (from notebook)
    print("Training kNN model...")
    knn = NearestNeighbors(n_neighbors=20, algorithm="brute", metric="cosine")
    knn.fit(X.T)   # Transpose because we want item-item similarity
    print("kNN model ready!")
else:
    X = None
    knn = None


# ====================== find_similar_movies function (from notebook) ======================
def find_similar_movies(movie_id, k=10, metric='cosine'):
    """
    Finds k-nearest neighbours for a given movie id (exactly like notebook)
    """
    if X is None or movie_id not in movie_mapper:
        return []

    X_T = X.T
    neighbour_ids = []

    movie_ind = movie_mapper[movie_id]
    movie_vec = X_T[movie_ind]

    if isinstance(movie_vec, (np.ndarray)):
        movie_vec = movie_vec.reshape(1, -1)

    kNN = NearestNeighbors(n_neighbors=k+1, algorithm="brute", metric=metric)
    kNN.fit(X_T)
    neighbour = kNN.kneighbors(movie_vec, return_distance=False)

    for i in range(1, k+1):   # start from 1 to skip the movie itself
        n = neighbour.item(i)
        neighbour_ids.append(movie_inv_mapper[n])

    return neighbour_ids


# ====================== Main recommendation function ======================
def collaborative_recommendations(top_n=12):
    """
    Item-Item Collaborative Filtering with Bayesian Average + Integer ID fix
    """
    if ratings.empty or not movie_titles:
        return []

    # Bayesian Average
    movie_stats = ratings.groupby('movieId')['rating'].agg(['count', 'mean']).reset_index()
    movie_stats.columns = ['movieId', 'rating_count', 'avg_rating']

    C = movie_stats['rating_count'].mean()
    m = movie_stats['avg_rating'].mean()

    def bayesian_avg(ratings):
        return (C * m + ratings.sum()) / (C + ratings.count())

    bayesian_scores = ratings.groupby('movieId')['rating'].apply(bayesian_avg).reset_index()
    bayesian_scores.columns = ['movieId', 'collab_score']

    top_movies = bayesian_scores.nlargest(top_n, 'collab_score')

    result = []
    for _, row in top_movies.iterrows():
        sim_id = int(row['movieId'])   # Force integer
        result.append({
            'id': sim_id,
            'title': movie_titles.get(sim_id, "Unknown Movie"),
            'tmdb_id': movie_tmdb.get(sim_id),           # ← Add this line
            'poster_path': '',
            'overview': '',
            'collab_score': round(float(row['collab_score']), 4)
        })
    
    return result
# ====================== PRECOMPUTE FOR SPEED ======================
print("Precomputing top collaborative movies for fast recommendations...")
PRECOMPUTED_COLLAB = collaborative_recommendations(top_n=20)
print(f"Precomputed {len(PRECOMPUTED_COLLAB)} movies successfully!")
