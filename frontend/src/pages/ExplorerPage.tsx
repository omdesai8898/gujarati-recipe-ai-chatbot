import React, { useState, useMemo } from 'react';
import { Search, Filter, Sparkles, X, SlidersHorizontal, ChefHat } from 'lucide-react';
import { Recipe, IngredientMatch } from '../types/recipe';
import { RecipeCard } from '../components/RecipeCard';
import { PantryMatcher } from '../components/PantryMatcher';

interface ExplorerPageProps {
  recipes: Recipe[];
  favorites: string[];
  onToggleFavorite: (id: string, e: React.MouseEvent) => void;
  onSelectRecipe: (id: string) => void;
}

export const ExplorerPage: React.FC<ExplorerPageProps> = ({
  recipes,
  favorites,
  onToggleFavorite,
  onSelectRecipe,
}) => {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [selectedDifficulty, setSelectedDifficulty] = useState('All');
  const [isJainOnly, setIsJainOnly] = useState(false);
  const [isNoOnionGarlicOnly, setIsNoOnionGarlicOnly] = useState(false);
  const [isVeganOnly, setIsVeganOnly] = useState(false);
  const [pantryMatches, setPantryMatches] = useState<IngredientMatch[] | null>(null);

  const categories = ['All', 'Farsan', 'Shaak & Curries', 'Kathiyawadi', 'Mithai', 'Rotli & Breads', 'Dal & Kadhi', 'Breakfast'];
  const difficulties = ['All', 'Easy', 'Medium', 'Hard'];

  const filteredRecipes = useMemo(() => {
    // If pantry matcher is active, show matching recipes
    let baseList = pantryMatches ? pantryMatches.map(m => m.recipe) : recipes;

    return baseList.filter((r) => {
      // Search text
      if (searchQuery.trim()) {
        const q = searchQuery.toLowerCase().trim();
        const matchesName = r.english_name.toLowerCase().includes(q) ||
          r.gujarati_name.toLowerCase().includes(q) ||
          r.hindi_name.toLowerCase().includes(q);
        const matchesDesc = r.description.toLowerCase().includes(q);
        const matchesIng = r.ingredients.some(i => i.item.toLowerCase().includes(q));
        if (!matchesName && !matchesDesc && !matchesIng) return false;
      }

      // Category filter
      if (selectedCategory !== 'All' && !r.category.toLowerCase().includes(selectedCategory.toLowerCase())) {
        return false;
      }

      // Difficulty filter
      if (selectedDifficulty !== 'All' && r.difficulty.toLowerCase() !== selectedDifficulty.toLowerCase()) {
        return false;
      }

      // Dietary filters
      if (isJainOnly && !r.dietary.is_jain_friendly) {
        return false;
      }
      if (isNoOnionGarlicOnly && r.dietary.has_onion_garlic) {
        return false;
      }
      if (isVeganOnly && !r.dietary.is_vegan) {
        return false;
      }

      return true;
    });
  }, [recipes, pantryMatches, searchQuery, selectedCategory, selectedDifficulty, isJainOnly, isNoOnionGarlicOnly, isVeganOnly]);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-10">
      {/* Header */}
      <div className="space-y-3">
        <h1 className="font-serif text-3xl sm:text-4xl font-bold text-charcoal-950">
          Gujarati Recipe Explorer
        </h1>
        <p className="text-xs font-semibold text-saffron-700 font-sans tracking-wide">
          અધિકૃત વાનગીઓનો ભંડાર • 30+ Authentic Heritage Dishes
        </p>
        <p className="text-sm text-charcoal-700 max-w-2xl">
          Search classic heritage dishes by name, regional style, dietary preferences, or use the Pantry Matcher below to find dishes you can cook right now.
        </p>
      </div>

      {/* Pantry Matcher Widget */}
      <PantryMatcher
        onMatchesFound={(matches) => setPantryMatches(matches)}
        onClear={() => setPantryMatches(null)}
      />

      {/* Filter and Search Bar */}
      <div className="bg-white rounded-2xl border border-[#E7E5E4] p-5 shadow-warm-sm space-y-4">
        {/* Search Input */}
        <div className="relative">
          <Search className="w-5 h-5 text-stone-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search recipes by name, ingredient, or spice (e.g. Besan, Undhiyu, Methi, Thepla)..."
            className="w-full pl-11 pr-10 py-2.5 rounded-xl border border-[#E7E5E4] text-sm text-charcoal-900 placeholder:text-stone-400 focus:outline-none focus:border-saffron-600 focus:ring-1 focus:ring-saffron-600 bg-[#FCF9F4]"
          />
          {searchQuery && (
            <button
              onClick={() => setSearchQuery('')}
              className="absolute right-3.5 top-1/2 -translate-y-1/2 text-stone-400 hover:text-charcoal-900"
            >
              <X className="w-4 h-4" />
            </button>
          )}
        </div>

        {/* Category Pills */}
        <div className="space-y-2">
          <span className="text-[11px] font-bold uppercase tracking-wider text-charcoal-700">
            Categories:
          </span>
          <div className="flex flex-wrap gap-2">
            {categories.map((cat) => (
              <button
                key={cat}
                onClick={() => setSelectedCategory(cat)}
                className={`text-xs font-semibold px-3.5 py-1.5 rounded-xl border transition-all ${
                  selectedCategory === cat
                    ? 'bg-saffron-600 text-white border-saffron-600 shadow-sm'
                    : 'bg-[#FAF7F2] hover:bg-[#F5EFEB] border-[#E7E5E4] text-charcoal-700'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>
        </div>

        {/* Dietary and Difficulty Controls */}
        <div className="flex flex-wrap items-center justify-between gap-4 pt-3 border-t border-[#F0EDE9]">
          <div className="flex flex-wrap items-center gap-3">
            <span className="text-xs font-bold text-charcoal-700 flex items-center gap-1">
              <SlidersHorizontal className="w-3.5 h-3.5 text-saffron-600" />
              <span>Dietary:</span>
            </span>

            <button
              onClick={() => setIsJainOnly(!isJainOnly)}
              className={`text-xs font-semibold px-3 py-1.5 rounded-xl border transition-all flex items-center gap-1.5 ${
                isJainOnly
                  ? 'bg-herb-700 text-white border-herb-700 shadow-sm'
                  : 'bg-[#FAF7F2] hover:bg-[#F5EFEB] border-[#E7E5E4] text-charcoal-700'
              }`}
            >
              <span>🪷 Strict Jain</span>
            </button>

            <button
              onClick={() => setIsNoOnionGarlicOnly(!isNoOnionGarlicOnly)}
              className={`text-xs font-semibold px-3 py-1.5 rounded-xl border transition-all flex items-center gap-1.5 ${
                isNoOnionGarlicOnly
                  ? 'bg-amber-600 text-white border-amber-600 shadow-sm'
                  : 'bg-[#FAF7F2] hover:bg-[#F5EFEB] border-[#E7E5E4] text-charcoal-700'
              }`}
            >
              <span>🚫 No Onion / Garlic</span>
            </button>

            <button
              onClick={() => setIsVeganOnly(!isVeganOnly)}
              className={`text-xs font-semibold px-3 py-1.5 rounded-xl border transition-all flex items-center gap-1.5 ${
                isVeganOnly
                  ? 'bg-green-700 text-white border-green-700 shadow-sm'
                  : 'bg-[#FAF7F2] hover:bg-[#F5EFEB] border-[#E7E5E4] text-charcoal-700'
              }`}
            >
              <span>🌱 100% Vegan</span>
            </button>
          </div>

          {/* Difficulty Dropdown */}
          <div className="flex items-center gap-2">
            <span className="text-xs text-charcoal-700">Difficulty:</span>
            <select
              value={selectedDifficulty}
              onChange={(e) => setSelectedDifficulty(e.target.value)}
              className="text-xs font-semibold bg-[#FAF7F2] border border-[#E7E5E4] rounded-lg px-2.5 py-1 text-charcoal-800"
            >
              {difficulties.map(d => (
                <option key={d} value={d}>{d}</option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {/* Results Header */}
      <div className="flex items-center justify-between">
        <span className="text-sm font-bold text-charcoal-900">
          Showing {filteredRecipes.length} of {recipes.length} authentic dishes
        </span>

        {pantryMatches && (
          <button
            onClick={() => setPantryMatches(null)}
            className="text-xs font-semibold text-saffron-600 hover:text-saffron-700 underline"
          >
            Clear pantry matcher filter
          </button>
        )}
      </div>

      {/* Recipe Grid */}
      {filteredRecipes.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredRecipes.map((recipe) => (
            <RecipeCard
              key={recipe.id}
              recipe={recipe}
              isFavorite={favorites.includes(recipe.id)}
              onToggleFavorite={onToggleFavorite}
              onSelect={onSelectRecipe}
            />
          ))}
        </div>
      ) : (
        <div className="bg-white rounded-3xl border border-[#E7E5E4] p-12 text-center space-y-4 shadow-warm-sm">
          <div className="w-16 h-16 rounded-full bg-saffron-50 flex items-center justify-center text-saffron-600 mx-auto">
            <ChefHat className="w-8 h-8" />
          </div>
          <h3 className="font-serif text-xl font-bold text-charcoal-950">
            No recipes matched your active filters
          </h3>
          <p className="text-xs text-charcoal-700 max-w-md mx-auto">
            Try adjusting your search keyword, category, or loosening the dietary filters to see more authentic Gujarati recipes.
          </p>
          <button
            onClick={() => {
              setSearchQuery('');
              setSelectedCategory('All');
              setSelectedDifficulty('All');
              setIsJainOnly(false);
              setIsNoOnionGarlicOnly(false);
              setIsVeganOnly(false);
              setPantryMatches(null);
            }}
            className="text-xs font-bold text-saffron-600 bg-saffron-50 border border-saffron-200 px-4 py-2 rounded-xl"
          >
            Reset All Filters
          </button>
        </div>
      )}
    </div>
  );
};
