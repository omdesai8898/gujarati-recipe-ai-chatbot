import React from 'react';
import { Clock, Users, Heart, Sparkles, ChefHat } from 'lucide-react';
import { Recipe } from '../types/recipe';

interface RecipeCardProps {
  recipe: Recipe;
  isFavorite: boolean;
  onToggleFavorite: (recipeId: string, e: React.MouseEvent) => void;
  onSelect: (recipeId: string) => void;
}

export const RecipeCard: React.FC<RecipeCardProps> = ({
  recipe,
  isFavorite,
  onToggleFavorite,
  onSelect,
}) => {
  const getDifficultyColor = (diff: string) => {
    switch (diff.toLowerCase()) {
      case 'easy':
        return 'bg-emerald-100 text-emerald-800 border-emerald-200';
      case 'medium':
        return 'bg-amber-100 text-amber-800 border-amber-200';
      case 'hard':
        return 'bg-rose-100 text-rose-800 border-rose-200';
      default:
        return 'bg-stone-100 text-stone-800 border-stone-200';
    }
  };

  return (
    <div
      onClick={() => onSelect(recipe.id)}
      className="group bg-white rounded-2xl border border-[#E7E5E4] overflow-hidden shadow-warm-sm hover:shadow-warm-md hover:-translate-y-1 transition-all duration-300 cursor-pointer flex flex-col h-full"
    >
      {/* Image & Badges */}
      <div className="relative h-48 w-full overflow-hidden bg-stone-100">
        <img
          src={recipe.image_url || 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=600&q=80'}
          alt={recipe.english_name}
          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
          onError={(e) => {
            (e.target as HTMLImageElement).src = 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=600&q=80';
          }}
        />
        <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-black/20" />

        {/* Favorite Button */}
        <button
          onClick={(e) => onToggleFavorite(recipe.id, e)}
          className={`absolute top-3 right-3 p-2 rounded-full backdrop-blur-md transition-all ${
            isFavorite
              ? 'bg-rose-500 text-white shadow-md'
              : 'bg-black/30 hover:bg-black/50 text-white'
          }`}
          title={isFavorite ? 'Remove from favorites' : 'Save to favorites'}
        >
          <Heart className={`w-4 h-4 ${isFavorite ? 'fill-current' : ''}`} />
        </button>

        {/* Top-left Category Pill */}
        <div className="absolute top-3 left-3 flex items-center gap-1.5 bg-white/95 backdrop-blur-md px-2.5 py-1 rounded-full text-xs font-semibold text-charcoal-800 shadow-sm">
          <span>{recipe.category}</span>
        </div>

        {/* Bottom Image Overlay with Gujarati script */}
        <div className="absolute bottom-2 left-3 right-3 flex items-end justify-between">
          <span className="text-white/90 text-sm font-semibold tracking-wide font-sans drop-shadow">
            {recipe.gujarati_name}
          </span>
          <span className="text-[11px] text-white/90 bg-black/40 px-2 py-0.5 rounded-md backdrop-blur-sm">
            {recipe.regional_style}
          </span>
        </div>
      </div>

      {/* Card Body */}
      <div className="p-5 flex-1 flex flex-col justify-between">
        <div className="space-y-2">
          {/* Title & Regional Style */}
          <div className="flex items-start justify-between gap-2">
            <h3 className="font-serif text-lg font-bold text-charcoal-950 group-hover:text-saffron-600 transition-colors line-clamp-1">
              {recipe.english_name}
            </h3>
          </div>

          <p className="text-xs text-charcoal-700 line-clamp-2 leading-relaxed">
            {recipe.description}
          </p>

          {/* Dietary tags */}
          <div className="flex flex-wrap gap-1.5 pt-1">
            {recipe.dietary.is_jain_friendly && (
              <span className="text-[10px] font-semibold px-2 py-0.5 rounded-full bg-emerald-50 text-herb-700 border border-herb-200">
                🪷 Jain Friendly
              </span>
            )}
            {recipe.dietary.is_vegan && (
              <span className="text-[10px] font-semibold px-2 py-0.5 rounded-full bg-green-50 text-green-700 border border-green-200">
                🌱 Vegan
              </span>
            )}
            {!recipe.dietary.has_onion_garlic && (
              <span className="text-[10px] font-semibold px-2 py-0.5 rounded-full bg-amber-50 text-amber-800 border border-amber-200">
                🚫 No Onion/Garlic
              </span>
            )}
          </div>
        </div>

        {/* Meta Bar */}
        <div className="pt-4 mt-4 border-t border-[#F0EDE9] flex items-center justify-between text-xs text-charcoal-700">
          <div className="flex items-center gap-1.5">
            <Clock className="w-3.5 h-3.5 text-saffron-600" />
            <span>{recipe.prep_time_minutes + recipe.cook_time_minutes} mins</span>
          </div>

          <div className="flex items-center gap-1.5">
            <Users className="w-3.5 h-3.5 text-herb-700" />
            <span>{recipe.serving_size} serv</span>
          </div>

          <span
            className={`text-[10px] font-bold px-2 py-0.5 rounded-full border ${getDifficultyColor(
              recipe.difficulty
            )}`}
          >
            {recipe.difficulty}
          </span>
        </div>
      </div>
    </div>
  );
};
