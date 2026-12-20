import React, { useState } from 'react';
import { Sparkles, Plus, X, Search, Carrot } from 'lucide-react';
import { api } from '../services/api';
import { IngredientMatch } from '../types/recipe';

interface PantryMatcherProps {
  onMatchesFound: (matches: IngredientMatch[]) => void;
  onClear: () => void;
}

const COMMON_STAPLES = [
  'Potatoes',
  'Besan',
  'Tomatoes',
  'Onion',
  'Ginger',
  'Methi (Fenugreek)',
  'Peanuts',
  'Yogurt (Dahi)',
  'Green Chilies',
  'Flattened Rice (Poha)',
  'Eggplant',
  'Sesame Seeds'
];

export const PantryMatcher: React.FC<PantryMatcherProps> = ({ onMatchesFound, onClear }) => {
  const [ingredients, setIngredients] = useState<string[]>(['Potatoes', 'Besan', 'Tomatoes']);
  const [inputVal, setInputVal] = useState('');
  const [isJain, setIsJain] = useState(false);
  const [loading, setLoading] = useState(false);
  const [matchCount, setMatchCount] = useState<number | null>(null);

  const addIngredient = (item: string) => {
    const trimmed = item.trim();
    if (trimmed && !ingredients.includes(trimmed)) {
      setIngredients([...ingredients, trimmed]);
      setInputVal('');
    }
  };

  const removeIngredient = (item: string) => {
    setIngredients(ingredients.filter(i => i !== item));
  };

  const handleSearch = async () => {
    if (ingredients.length === 0) return;
    try {
      setLoading(true);
      const res = await api.searchByIngredients({
        ingredients,
        is_jain: isJain
      });
      setMatchCount(res.total_matches);
      onMatchesFound(res.matches);
    } catch (e) {
      console.error('Failed to search pantry ingredients:', e);
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setIngredients([]);
    setMatchCount(null);
    onClear();
  };

  return (
    <div className="bg-gradient-to-br from-white to-[#FAF7F2] rounded-3xl border border-[#E7E5E4] p-6 sm:p-8 shadow-warm-md space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <div className="w-12 h-12 rounded-2xl bg-amber-500/10 border border-amber-500/20 flex items-center justify-center text-saffron-600">
            <Carrot className="w-6 h-6" />
          </div>
          <div>
            <h2 className="font-serif text-2xl font-bold text-charcoal-950">
              Ingredient-Based Recipe Finder
            </h2>
            <p className="text-xs text-charcoal-700">
              Tell Rasoi Mitra what you have in your kitchen, and find suitable Gujarati dishes.
            </p>
          </div>
        </div>

        <div className="flex items-center gap-3">
          <label className="flex items-center gap-2 text-xs font-semibold text-charcoal-800 cursor-pointer select-none bg-white px-3 py-1.5 rounded-xl border border-[#E7E5E4]">
            <input
              type="checkbox"
              checked={isJain}
              onChange={(e) => setIsJain(e.target.checked)}
              className="accent-herb-700 rounded w-4 h-4"
            />
            <span>Strict Jain (No Root Veggies)</span>
          </label>
        </div>
      </div>

      {/* Selected Tags */}
      <div className="flex flex-wrap items-center gap-2 min-h-11 p-2.5 rounded-2xl bg-white border border-[#E7E5E4]">
        {ingredients.map((ing) => (
          <span
            key={ing}
            className="inline-flex items-center gap-1.5 bg-saffron-50 text-saffron-800 text-xs font-semibold px-3 py-1.5 rounded-full border border-saffron-200 shadow-xs"
          >
            <span>{ing}</span>
            <button
              onClick={() => removeIngredient(ing)}
              className="hover:text-rose-600 transition-colors"
            >
              <X className="w-3.5 h-3.5" />
            </button>
          </span>
        ))}

        <input
          type="text"
          value={inputVal}
          onChange={(e) => setInputVal(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Enter') {
              e.preventDefault();
              addIngredient(inputVal);
            }
          }}
          placeholder={ingredients.length === 0 ? "Type ingredients (e.g. potato, besan, methi) and press Enter..." : "Add more..."}
          className="flex-1 min-w-[180px] bg-transparent text-xs text-charcoal-900 placeholder:text-stone-400 focus:outline-none px-2 py-1"
        />
      </div>

      {/* Quick Staples Recommendations */}
      <div className="space-y-2">
        <span className="text-[11px] font-bold uppercase tracking-wider text-charcoal-700">
          Quick Staples to Add:
        </span>
        <div className="flex flex-wrap gap-1.5">
          {COMMON_STAPLES.map((staple) => {
            const isAdded = ingredients.includes(staple);
            return (
              <button
                key={staple}
                onClick={() => isAdded ? removeIngredient(staple) : addIngredient(staple)}
                className={`text-xs font-medium px-2.5 py-1 rounded-lg border transition-all ${
                  isAdded
                    ? 'bg-saffron-600 text-white border-saffron-600 shadow-xs'
                    : 'bg-white hover:bg-stone-50 border-[#E7E5E4] text-charcoal-700'
                }`}
              >
                {isAdded ? '✓ ' : '+ '}
                {staple}
              </button>
            );
          })}
        </div>
      </div>

      {/* Action Buttons & Match Badge */}
      <div className="flex flex-wrap items-center justify-between gap-4 pt-2">
        <div className="flex items-center gap-3">
          <button
            onClick={handleSearch}
            disabled={ingredients.length === 0 || loading}
            className="bg-saffron-600 hover:bg-saffron-700 disabled:opacity-50 text-white text-sm font-semibold px-6 py-2.5 rounded-xl shadow-md shadow-saffron-600/20 hover:scale-[1.02] active:scale-[0.98] transition-all flex items-center gap-2"
          >
            <Sparkles className="w-4 h-4" />
            <span>{loading ? 'Finding Recipes...' : 'Find Matching Dishes'}</span>
          </button>

          {ingredients.length > 0 && (
            <button
              onClick={handleReset}
              className="text-xs text-charcoal-700 hover:text-charcoal-950 px-3 py-2"
            >
              Clear All
            </button>
          )}
        </div>

        {matchCount !== null && (
          <div className="text-xs font-semibold px-3 py-1.5 rounded-xl bg-emerald-50 text-herb-800 border border-herb-200">
            🎉 Found {matchCount} matching Gujarati recipes!
          </div>
        )}
      </div>
    </div>
  );
};
