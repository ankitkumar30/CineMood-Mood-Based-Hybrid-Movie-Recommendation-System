function MovieCard({ movie }) {
  let posterUrl = "";

  // Priority 1: Use poster_path if available
  if (movie.poster_path && movie.poster_path.trim() !== "") {
    if (movie.poster_path.startsWith("http")) {
      posterUrl = movie.poster_path;
    } else {
      posterUrl = `https://image.tmdb.org/t/p/w500${movie.poster_path}`;
    }
  } 
  // Priority 2: Try building from tmdb_id if poster_path is missing
  else if (movie.tmdb_id) {
    posterUrl = `https://image.tmdb.org/t/p/w500/${movie.tmdb_id}`;
  }

  const hasPoster = posterUrl && posterUrl.trim() !== "";

  return (
    <div className="w-44 flex-shrink-0 cursor-pointer group">
      {hasPoster ? (
        <img
          src={posterUrl}
          alt={movie.title}
          className="w-full h-64 object-cover rounded-2xl shadow-2xl group-hover:scale-105 transition-all duration-300"
          onError={(e) => {
            e.target.style.display = "none";
          }}
        />
      ) : (
        // Clean fallback
        <div className="w-full h-64 bg-zinc-800 rounded-2xl flex flex-col items-center justify-center p-5 shadow-xl border border-zinc-700">
          <div className="text-6xl mb-4 opacity-75">🎬</div>
          <p className="text-white text-center text-sm font-semibold leading-tight line-clamp-3 px-2">
            {movie.title}
          </p>
          {movie.year && (
            <p className="text-gray-400 text-xs mt-3">{movie.year}</p>
          )}
        </div>
      )}

      <div className="mt-3.5 px-1">
        <h3 className="text-white text-[15px] font-medium leading-tight line-clamp-2">
          {movie.title}
        </h3>
        {movie.year && (
          <p className="text-gray-400 text-xs mt-1.5">{movie.year}</p>
        )}
      </div>
    </div>
  );
}

export default MovieCard;