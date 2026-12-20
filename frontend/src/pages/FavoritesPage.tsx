import React from 'react';
import { Heart, ChefHat, ArrowRight } from 'lucide-react';
import { Recipe } from '../types/recipe';
import { RecipeCard } from '../components/RecipeCard';

interface FavoritesPageProps {
  favoriteIds: string[];
  recipes: Recipe[];
  onToggleFavorite: (id: string, e: React.MouseEvent) => void;
  onSelectRecipe: (id: string) => void;
  onNavigate: (page: string) => void;
}

export const FavoritesPage: React.FC<FavoritesPageProps> = ({
  favoriteIds,
  recipes,
  onToggleFavorite,
  onSelectRecipe,
  onNavigate,
}) => {
  const favoriteRecipes = recipes.filter(r => favoriteIds.includes(r.id));

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-6 border-b border-[#E7E5E4]">
        <div>
          <div className="flex items-center gap-2">
            <h1 className="font-serif text-3xl sm:text-4xl font-bold text-charcoal-950">
              My Saved Recipes
            </h1>
            <span className="p-1 rounded-full bg-rose-50 text-rose-500">
              <Heart className="w-5 h-5 fill-current" />
            </span>
          </div>
          <p className="text-xs font-semibold text-saffron-700 font-sans tracking-wide mt-1">
            મારી મનપસંદ વાનગીઓ • Your curated culinary cookbook
          </p>
        </div>

        <span className="text-xs font-bold px-3 py-1.5 rounded-full bg-saffron-50 text-saffron-800 border border-saffron-200 self-start sm:self-auto">
          {favoriteRecipes.length} Recipes Bookmarked
        </span>
      </div>

      {/* Grid or Empty State */}
      {favoriteRecipes.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {favoriteRecipes.map((recipe) => (
            <RecipeCard
              key={recipe.id}
              recipe={recipe}
              isFavorite={true}
              onToggleFavorite={onToggleFavorite}
              onSelect={onSelectRecipe}
            />
          ))}
        </div>
      ) : (
        <div className="bg-white rounded-3xl border border-[#E7E5E4] p-16 text-center space-y-6 shadow-warm-sm max-w-2xl mx-auto my-12">
          <div className="w-20 h-20 rounded-full bg-rose-50 text-rose-500 flex items-center justify-center mx-auto">
            <Heart className="w-10 h-10 stroke-[1.5]" />
          </div>

          <div className="space-y-2">
            <h2 className="font-serif text-2xl font-bold text-charcoal-950">
              No saved recipes yet
            </h2>
            <p className="text-xs text-charcoal-700 leading-relaxed max-w-md mx-auto">
              Whenever you find a Gujarati dish you love (like Surti Locho, Undhiyu, or Khandvi), tap the heart icon to save it here for quick cooking!
            </p>
          </div>

          <button
            onClick={() => onNavigate('explorer')}
            className="bg-saffron-600 hover:bg-saffron-700 text-white font-semibold text-sm px-6 py-3 rounded-xl shadow-md shadow-saffron-600/20 transition-all inline-flex items-center gap-2"
          >
            <ChefHat className="w-4 h-4" />
            <span>Explore 30+ Authentic Recipes</span>
            <ArrowRight className="w-4 h-4 ml-1" />
          </button>
        </div>
      )}
    </div>
  );
};
