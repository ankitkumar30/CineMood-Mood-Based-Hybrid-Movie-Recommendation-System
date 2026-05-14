const Navbar = () => {
  return (
    <nav className="fixed top-0 w-full bg-black/90 z-50 px-8 py-5 flex items-center justify-between">
      <h1 className="text-4xl font-bold text-red-600 tracking-tighter">CineMood</h1>
      
      <div className="flex items-center gap-8 text-lg">
        <a href="#" className="hover:text-red-500 transition">Home</a>
        <a href="#" className="hover:text-red-500 transition">Movies</a>
        <a href="#" className="hover:text-red-500 transition">My List</a>
      </div>

      <button className="bg-red-600 px-6 py-2 rounded-full hover:bg-red-700 transition">
        Sign In
      </button>
    </nav>
  );
};

export default Navbar;