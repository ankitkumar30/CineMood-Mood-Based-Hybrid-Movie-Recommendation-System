import MovieCard from './MovieCard';

const MovieRow = ({ title, movies }) => {
  return (
    <div className="mb-12">
      <h3 className="text-2xl mb-5 font-semibold">{title}</h3>
      <div className="flex gap-4 overflow-x-auto pb-8">
        {movies.map((movie) => (
          <MovieCard key={movie.id} movie={movie} />
        ))}
      </div>
    </div>
  );
};

export default MovieRow;