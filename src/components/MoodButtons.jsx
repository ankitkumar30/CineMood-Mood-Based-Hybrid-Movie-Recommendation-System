const MoodButtons = ({ moods, selectedMood, onMoodSelect }) => {
  return (
    <div className="flex flex-wrap gap-4 mb-12">
      {moods.map((mood) => (
        <button
          key={mood.name}
          onClick={() => onMoodSelect(mood.name)}
          className={`px-8 py-4 rounded-2xl text-xl font-medium transition hover:scale-110 flex items-center gap-3 ${mood.color} ${selectedMood === mood.name ? 'ring-4 ring-white scale-105' : ''}`}
        >
          {mood.emoji} {mood.name}
        </button>
      ))}
    </div>
  );
};

export default MoodButtons;