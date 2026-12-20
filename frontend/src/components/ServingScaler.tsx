import React, { useState } from 'react';
import { Minus, Plus, Users, Check, Sparkles } from 'lucide-react';
import { Recipe, Ingredient } from '../types/recipe';
import { api } from '../services/api';

interface ServingScalerProps {
  recipe: Recipe;
}

export const ServingScaler: React.FC<ServingScalerProps> = ({ recipe }) => {
  const [servings, setServings] = useState<number>(recipe.serving_size || 4);
  const [checkedIngredients, setCheckedIngredients] = useState<Record<number, boolean>>({});
  const [loading, setLoading] = useState(false);
  const [scaledList, setScaledList] = useState<any[]>([]);

  const multiplier = servings / (recipe.serving_size || 4);

  const handleAdjust = async (delta: number) => {
    const next = Math.max(1, Math.min(30, servings + delta));
    setServings(next);

    try {
      setLoading(true);
      const res = await api.scaleRecipe(recipe.id, next);
      setScaledList(res.ingredients);
    } catch (e) {
      console.warn('Backend scale fallback to local multiplier');
    } finally {
      setLoading(false);
    }
  };

  const toggleCheck = (idx: number) => {
    setCheckedIngredients(prev => ({
      ...prev,
      [idx]: !prev[idx]
    }));
  };

  const ingredientsToRender = scaledList.length > 0 ? scaledList : recipe.ingredients.map(i => ({
    item: i.item,
    scaled_quantity: Math.round(i.quantity * multiplier * 100) / 100,
    unit: i.unit,
    notes: i.notes,
    is_jain_friendly: i.is_jain_friendly,
    jain_substitute: i.jain_substitute
  }));

  return (
    <div className="bg-white rounded-2xl border border-[#E7E5E4] p-6 shadow-warm-sm space-y-6">
      {/* Scaler Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-[#F0EDE9]">
        <div>
          <h3 className="font-serif text-xl font-bold text-charcoal-950 flex items-center gap-2">
            <span>Ingredients & Portions</span>
            {multiplier !== 1 && (
              <span className="text-xs font-sans font-semibold px-2 py-0.5 rounded-full bg-saffron-100 text-saffron-700">
                Scaled {multiplier}x
              </span>
            )}
          </h3>
          <p className="text-xs text-charcoal-700">
            Adjust servings to automatically calculate proportional ingredient amounts.
          </p>
        </div>

        {/* Serving Adjuster Control */}
        <div className="flex items-center gap-3 bg-[#FAF7F2] p-1.5 rounded-xl border border-[#E7E5E4] self-start sm:self-auto">
          <span className="text-xs font-semibold text-charcoal-700 px-2 flex items-center gap-1">
            <Users className="w-3.5 h-3.5 text-saffron-600" />
            <span>Servings:</span>
          </span>

          <button
            onClick={() => handleAdjust(-1)}
            disabled={servings <= 1}
            className="w-8 h-8 rounded-lg bg-white border border-[#E7E5E4] flex items-center justify-center text-charcoal-800 hover:bg-saffron-50 disabled:opacity-40 transition-colors shadow-xs"
          >
            <Minus className="w-3.5 h-3.5" />
          </button>

          <span className="w-8 text-center font-bold text-base text-charcoal-950">
            {servings}
          </span>

          <button
            onClick={() => handleAdjust(1)}
            disabled={servings >= 30}
            className="w-8 h-8 rounded-lg bg-white border border-[#E7E5E4] flex items-center justify-center text-charcoal-800 hover:bg-saffron-50 disabled:opacity-40 transition-colors shadow-xs"
          >
            <Plus className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>

      {/* Ingredients List */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
        {ingredientsToRender.map((ing, idx) => {
          const isChecked = !!checkedIngredients[idx];
          return (
            <div
              key={idx}
              onClick={() => toggleCheck(idx)}
              className={`flex items-start gap-3 p-3.5 rounded-xl border transition-all cursor-pointer select-none ${
                isChecked
                  ? 'bg-emerald-50/60 border-emerald-200 text-charcoal-700'
                  : 'bg-[#FCF9F4] hover:bg-[#FAF7F2] border-[#E7E5E4] text-charcoal-900'
              }`}
            >
              <div
                className={`w-5 h-5 rounded-md mt-0.5 flex items-center justify-center transition-colors ${
                  isChecked
                    ? 'bg-herb-700 text-white'
                    : 'border border-[#D6D3D1] bg-white'
                }`}
              >
                {isChecked && <Check className="w-3.5 h-3.5 stroke-[3]" />}
              </div>

              <div className="flex-1 text-sm">
                <div className="flex items-baseline justify-between gap-2">
                  <span className={`font-medium ${isChecked ? 'line-through text-stone-400' : ''}`}>
                    {ing.item}
                  </span>
                  <span className="font-bold text-saffron-700 whitespace-nowrap">
                    {ing.scaled_quantity ?? ing.quantity} {ing.unit}
                  </span>
                </div>
                {ing.notes && (
                  <p className="text-xs text-charcoal-700 mt-0.5">{ing.notes}</p>
                )}
                {ing.jain_substitute && (
                  <p className="text-[11px] text-herb-700 mt-0.5 font-medium">
                    🪷 Jain option: {ing.jain_substitute}
                  </p>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
