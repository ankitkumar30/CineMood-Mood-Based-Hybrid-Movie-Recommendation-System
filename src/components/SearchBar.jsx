import { useState } from 'react';

const SearchBar = ({ onSearch }) => {
  const [query, setQuery] = useState('');

  const handleChange = (e) => {
    const value = e.target.value;
    setQuery(value);
    onSearch(value);        // Send search to parent immediately
  };

  return (
    <div className="mb-10">
      <div className="relative max-w-lg mx-auto">
        <input
          type="text"
          value={query}
          onChange={handleChange}
          placeholder="Search for movies, genres, actors..."
          className="w-full bg-gray-900 border border-gray-700 focus:border-red-600 rounded-full px-6 py-4 text-lg placeholder-gray-400 focus:outline-none transition-all"
        />
        <span className="absolute right-6 top-1/2 -translate-y-1/2 text-gray-400 text-xl">🔍</span>
      </div>
    </div>
  );
};

export default SearchBar;