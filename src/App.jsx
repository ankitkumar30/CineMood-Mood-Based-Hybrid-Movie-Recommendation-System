import { useState, useEffect } from 'react';
import Navbar from './components/Navbar';
import MoodButtons from './components/MoodButtons';
import MovieRow from './components/MovieRow';
import SearchBar from './components/SearchBar';
import axios from 'axios';
import MovieCard from './components/MovieCard';

function App() {
  const [popularMovies, setPopularMovies] = useState([]);
  const [allMovies, setAllMovies] = useState([]);        // For searching
  const [filteredMovies, setFilteredMovies] = useState([]);
  const [recommendedMovies, setRecommendedMovies] = useState([]);
  const [selectedMood, setSelectedMood] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(false);

  const moods = [
    { name: "Happy", emoji: "😊", color: "bg-yellow-500" },
    { name: "Sad", emoji: "😢", color: "bg-blue-500" },
    { name: "Excited", emoji: "🤩", color: "bg-pink-500" },
    { name: "Calm", emoji: "😌", color: "bg-green-500" },
    { name: "Angry", emoji: "😠", color: "bg-red-500" },
    { name: "Romantic", emoji: "❤️", color: "bg-purple-500" },
  ];

// Fetch more movies + trending
    useEffect(() => {
    const fetchMovies = async () => {
      try {
        const API_KEY = "a2133ceed814565dd456f21b7e060c42";
        const res = await axios.get(
          `https://api.themoviedb.org/3/movie/popular?api_key=${API_KEY}&language=en-US&page=1`
        );
        const movies = res.data.results.slice(0, 20);
        setPopularMovies(movies);
        setAllMovies(movies);
        setFilteredMovies(movies);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchMovies();
  }, []);
  
  // Search Function - Improved
  // Real TMDB Search when user types
  const handleSearch = async (query) => {
    setSearchQuery(query);
    
    if (!query || !query.trim()) {
      setFilteredMovies(popularMovies);
      return;
    }

    try {
      const API_KEY = "a2133ceed814565dd456f21b7e060c42";   // ← Your key
      const res = await axios.get(
        `https://api.themoviedb.org/3/search/movie?api_key=${API_KEY}&query=${query}&language=en-US&page=1`
      );
      
      setFilteredMovies(res.data.results.slice(0, 20));
    } catch (err) {
      console.error("Search error:", err);
      setFilteredMovies([]);
    }
  };
  // Mood Selection
const handleMoodSelect = async (mood) => {
  setSelectedMood(mood);
  setLoading(true);
  setRecommendedMovies([]);

  try {
    const response = await fetch(`http://127.0.0.1:8000/recommend?mood=${mood}`);
    const data = await response.json();

    console.log("Data received:", data);           // ← Add this line

    if (data.recommendations && data.recommendations.length > 0) {
      setRecommendedMovies(data.recommendations);
    } else {
      console.log("No recommendations found");     // ← Add this line
    }
  } catch (error) {
    console.error("Error:", error);
  } finally {
    setLoading(false);
  }
};
 

  return (
  <div className="min-h-screen bg-[#141414] text-white pb-10">
    <Navbar />
    
    <div className="pt-28 px-8">
      <h2 className="text-3xl mb-8">How are you feeling today?</h2>
      
      <MoodButtons 
        moods={moods} 
        selectedMood={selectedMood} 
        onMoodSelect={handleMoodSelect} 
      />

      <SearchBar onSearch={handleSearch} />

      {/* Popular Movies */}
      <MovieRow title="Popular on CineMood" movies={filteredMovies} />

        {/* ==================== RECOMMENDED SECTION ==================== */}

        {loading && (
          <div className="px-8 py-10 flex flex-col items-center justify-center">
            <div className="animate-spin rounded-full h-12 w-12 border-t-4 border-b-4 border-red-600 mb-4"></div>
            <p className="text-white text-xl">Loading personalized recommendations...</p>
            <p className="text-gray-400 text-sm mt-1">Please wait a moment</p>
          </div>
        )}

        {!loading && selectedMood && recommendedMovies.length > 0 && (
          <div className="px-8 pb-10">
            <div className="flex items-center justify-between mb-6">
              <h2 className="text-white text-3xl font-bold tracking-tight">
                Because you feel {selectedMood}...
              </h2>
              <button
                onClick={() => {
                  setRecommendedMovies([]);
                  setSelectedMood(null);
                }}
                className="text-sm text-gray-400 hover:text-white transition-colors"
              >
                Clear
              </button>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 xl:grid-cols-6 gap-x-4 gap-y-8">
              {recommendedMovies.map((movie) => (
                <MovieCard key={movie.id} movie={movie} />
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;