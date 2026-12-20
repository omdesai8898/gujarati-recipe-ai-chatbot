import React, { useState } from 'react';
import { ArrowLeft, Clock, Users, Heart, Share2, ChefHat, Check, Sparkles, AlertCircle } from 'lucide-react';
import { Recipe } from '../types/recipe';
import { ServingScaler } from '../components/ServingScaler';
import { RecipeCard } from '../components/RecipeCard';

interface RecipeDetailsPageProps {
  recipe: Recipe;
  allRecipes: Recipe[];
  isFavorite: boolean;
  onToggleFavorite: (id: string, e: React.MouseEvent) => void;
  onBack: () => void;
  onSelectRecipe: (id: string) => void;
}

export const RecipeDetailsPage: React.FC<RecipeDetailsPageProps> = ({
  recipe,
  allRecipes,
  isFavorite,
  onToggleFavorite,
  onBack,
  onSelectRecipe,
}) => {
  const [completedSteps, setCompletedSteps] = useState<Record<number, boolean>>({});
  const [copied, setCopied] = useState(false);

  const toggleStep = (idx: number) => {
    setCompletedSteps(prev => ({
      ...prev,
      [idx]: !prev[idx]
    }));
  };

  const handleShare = () => {
    if (navigator.clipboard) {
      navigator.clipboard.writeText(window.location.href);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  const relatedRecipes = allRecipes
    .filter(r => r.category === recipe.category && r.id !== recipe.id)
    .slice(0, 3);

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-12">
      {/* Top Bar Navigation & Actions */}
      <div className="flex items-center justify-between">
        <button
          onClick={onBack}
          className="inline-flex items-center gap-2 text-xs font-semibold text-charcoal-700 hover:text-saffron-600 bg-white border border-[#E7E5E4] px-4 py-2 rounded-xl shadow-xs transition-colors"
        >
          <ArrowLeft className="w-4 h-4" />
          <span>Back to Explorer</span>
        </button>

        <div className="flex items-center gap-2">
          <button
            onClick={handleShare}
            className="inline-flex items-center gap-1.5 text-xs font-semibold text-charcoal-700 bg-white border border-[#E7E5E4] hover:bg-stone-50 px-3.5 py-2 rounded-xl shadow-xs transition-colors"
          >
            <Share2 className="w-4 h-4" />
            <span>{copied ? 'Copied Link!' : 'Share'}</span>
          </button>

          <button
            onClick={(e) => onToggleFavorite(recipe.id, e)}
            className={`inline-flex items-center gap-1.5 text-xs font-semibold px-4 py-2 rounded-xl shadow-xs transition-all ${
              isFavorite
                ? 'bg-rose-500 text-white'
                : 'bg-white border border-[#E7E5E4] text-charcoal-700 hover:bg-rose-50 hover:text-rose-600'
            }`}
          >
            <Heart className={`w-4 h-4 ${isFavorite ? 'fill-current' : ''}`} />
            <span>{isFavorite ? 'Saved in Favorites' : 'Add to Favorites'}</span>
          </button>
        </div>
      </div>

      {/* Hero Dish Banner */}
      <div className="relative rounded-3xl overflow-hidden border border-[#E7E5E4] shadow-warm-lg bg-white">
        <div className="relative h-72 sm:h-96 w-full overflow-hidden bg-stone-100">
          <img
            src={recipe.image_url || 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=1200&q=80'}
            alt={recipe.english_name}
            className="w-full h-full object-cover"
          />
          <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/30 to-black/10" />

          {/* Floating Badges */}
          <div className="absolute top-4 left-4 flex flex-wrap gap-2">
            <span className="text-xs font-bold px-3 py-1 rounded-full bg-saffron-600 text-white shadow-sm">
              {recipe.category}
            </span>
            <span className="text-xs font-bold px-3 py-1 rounded-full bg-white/90 backdrop-blur-md text-charcoal-900 shadow-sm">
              {recipe.regional_style}
            </span>
          </div>

          {/* Hero Titles in 3 Languages */}
          <div className="absolute bottom-6 left-6 right-6 text-white space-y-2">
            <div className="flex flex-wrap items-baseline gap-3">
              <h1 className="font-serif text-3xl sm:text-5xl font-bold tracking-tight">
                {recipe.english_name}
              </h1>
              <span className="font-sans text-xl sm:text-2xl font-bold text-saffron-300 drop-shadow">
                {recipe.gujarati_name}
              </span>
              <span className="font-sans text-base sm:text-lg text-stone-200">
                ({recipe.hindi_name})
              </span>
            </div>

            <p className="text-sm text-stone-200 max-w-3xl line-clamp-2">
              {recipe.description}
            </p>
          </div>
        </div>

        {/* Quick Recipe Metrics Ribbon */}
        <div className="grid grid-cols-2 sm:grid-cols-4 divide-x divide-[#F0EDE9] bg-[#FAF7F2] p-4 text-center text-xs">
          <div className="py-2">
            <span className="text-stone-400 block uppercase text-[10px] font-bold">Prep Time</span>
            <span className="font-bold text-charcoal-900 text-sm mt-0.5 inline-flex items-center gap-1">
              <Clock className="w-3.5 h-3.5 text-saffron-600" />
              {recipe.prep_time_minutes} mins
            </span>
          </div>
          <div className="py-2">
            <span className="text-stone-400 block uppercase text-[10px] font-bold">Cooking Time</span>
            <span className="font-bold text-charcoal-900 text-sm mt-0.5 inline-flex items-center gap-1">
              <Clock className="w-3.5 h-3.5 text-herb-700" />
              {recipe.cook_time_minutes} mins
            </span>
          </div>
          <div className="py-2">
            <span className="text-stone-400 block uppercase text-[10px] font-bold">Default Servings</span>
            <span className="font-bold text-charcoal-900 text-sm mt-0.5 inline-flex items-center gap-1">
              <Users className="w-3.5 h-3.5 text-saffron-700" />
              {recipe.serving_size} people
            </span>
          </div>
          <div className="py-2">
            <span className="text-stone-400 block uppercase text-[10px] font-bold">Difficulty</span>
            <span className="font-bold text-charcoal-900 text-sm mt-0.5 block">
              {recipe.difficulty}
            </span>
          </div>
        </div>
      </div>

      {/* Serving Scaler & Ingredients Checklist */}
      <ServingScaler recipe={recipe} />

      {/* Step-by-Step Cooking Instructions */}
      <div className="bg-white rounded-3xl border border-[#E7E5E4] p-6 sm:p-8 shadow-warm-sm space-y-6">
        <div className="border-b border-[#F0EDE9] pb-4">
          <h2 className="font-serif text-2xl font-bold text-charcoal-950 flex items-center gap-2">
            <span>Step-by-Step Cooking Method</span>
            <span className="text-xs font-sans font-semibold text-saffron-700 bg-saffron-50 px-2.5 py-1 rounded-full border border-saffron-200">
              બનાવવાની રીત
            </span>
          </h2>
          <p className="text-xs text-charcoal-700 mt-1">
            Follow each step and check off as you complete your dish.
          </p>
        </div>

        <div className="space-y-4">
          {recipe.instructions.map((step, idx) => {
            const isDone = !!completedSteps[idx];
            return (
              <div
                key={idx}
                onClick={() => toggleStep(idx)}
                className={`p-4 sm:p-5 rounded-2xl border transition-all cursor-pointer flex items-start gap-4 select-none ${
                  isDone
                    ? 'bg-emerald-50/50 border-emerald-200 text-charcoal-700'
                    : 'bg-[#FCF9F4] hover:bg-[#FAF7F2] border-[#E7E5E4] text-charcoal-900'
                }`}
              >
                {/* Step Number or Check */}
                <div
                  className={`w-8 h-8 rounded-xl font-bold text-sm flex items-center justify-center shrink-0 transition-colors ${
                    isDone
                      ? 'bg-herb-700 text-white'
                      : 'bg-saffron-100 text-saffron-800'
                  }`}
                >
                  {isDone ? <Check className="w-4 h-4 stroke-[3]" /> : idx + 1}
                </div>

                <div className="flex-1 text-sm leading-relaxed pt-1">
                  <p className={isDone ? 'line-through text-stone-400' : ''}>
                    {step}
                  </p>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Chef's Secret Tips & Cultural Variations */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Pro Tips */}
        <div className="bg-gradient-to-br from-amber-50 to-orange-50/40 rounded-3xl border border-amber-200 p-6 space-y-4">
          <div className="flex items-center gap-2 text-saffron-800 font-bold text-base">
            <ChefHat className="w-5 h-5 text-saffron-600" />
            <h3>Chef's Secret Tips (રસોઈની ટિપ્સ)</h3>
          </div>
          <ul className="space-y-2 text-xs sm:text-sm text-charcoal-800 leading-relaxed">
            {recipe.cooking_tips.map((tip, idx) => (
              <li key={idx} className="flex items-start gap-2">
                <span className="text-saffron-600 font-bold">•</span>
                <span>{tip}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Variations & Dietary Substitutes */}
        <div className="bg-white rounded-3xl border border-[#E7E5E4] p-6 space-y-4 shadow-warm-sm">
          <div className="flex items-center gap-2 text-charcoal-900 font-bold text-base">
            <Sparkles className="w-5 h-5 text-herb-700" />
            <h3>Variations & Regional Styles</h3>
          </div>
          <div className="flex flex-wrap gap-2">
            {recipe.variations && recipe.variations.length > 0 ? (
              recipe.variations.map((v, idx) => (
                <span
                  key={idx}
                  className="text-xs bg-[#FAF7F2] border border-[#E7E5E4] text-charcoal-800 px-3 py-1.5 rounded-xl font-medium"
                >
                  {v}
                </span>
              ))
            ) : (
              <p className="text-xs text-charcoal-700">Traditional family recipe passed through generations.</p>
            )}
          </div>

          <div className="pt-3 border-t border-[#F0EDE9] text-xs text-charcoal-700 space-y-1">
            <p className="font-semibold text-charcoal-900">Dietary Verification:</p>
            <p>• Jain Compatibility: {recipe.dietary.is_jain_friendly ? 'Verified Authentic Jain' : 'Modify with raw banana substitutes'}</p>
            <p>• Satvik (No Onion/Garlic): {!recipe.dietary.has_onion_garlic ? 'Verified Pure Satvik' : 'Contains onion or garlic in Kathiyawadi style'}</p>
          </div>
        </div>
      </div>

      {/* Related Recipes Carousel */}
      {relatedRecipes.length > 0 && (
        <div className="space-y-6 pt-4">
          <div className="flex items-center justify-between">
            <h3 className="font-serif text-2xl font-bold text-charcoal-950">
              More in {recipe.category}
            </h3>
            <span className="text-xs text-saffron-700 font-semibold">
              Authentic Pairings
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {relatedRecipes.map((rel) => (
              <RecipeCard
                key={rel.id}
                recipe={rel}
                isFavorite={isFavorite}
                onToggleFavorite={onToggleFavorite}
                onSelect={onSelectRecipe}
              />
            ))}
          </div>
        </div>
      )}
    </div>
  );
};
