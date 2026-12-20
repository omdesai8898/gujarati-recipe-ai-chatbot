export interface Ingredient {
  item: string;
  quantity: number;
  unit: string;
  notes?: string;
  is_jain_friendly?: boolean;
  jain_substitute?: string;
}

export interface Dietary {
  is_vegetarian: boolean;
  is_jain_friendly: boolean;
  is_vegan: boolean;
  has_onion_garlic: boolean;
}

export interface Recipe {
  id: string;
  english_name: string;
  gujarati_name: string;
  hindi_name: string;
  category: string;
  difficulty: string;
  prep_time_minutes: number;
  cook_time_minutes: number;
  serving_size: number;
  regional_style: string;
  description: string;
  image_url?: string;
  ingredients: Ingredient[];
  instructions: string[];
  cooking_tips: string[];
  variations: string[];
  dietary: Dietary;
}

export interface ScaledIngredient {
  item: string;
  original_quantity: number;
  scaled_quantity: number;
  unit: string;
  notes?: string;
  is_jain_friendly?: boolean;
  jain_substitute?: string;
}

export interface ScaledRecipe {
  id: string;
  english_name: string;
  gujarati_name: string;
  original_servings: number;
  target_servings: number;
  multiplier: number;
  ingredients: ScaledIngredient[];
}

export interface ChatMessage {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  language: string;
  is_transliterated?: boolean;
  transliterated_gujarati?: string;
  recipe_cards?: {
    id: string;
    english_name: string;
    gujarati_name: string;
    hindi_name: string;
    category: string;
    difficulty: string;
    prep_time_minutes: number;
    cook_time_minutes: number;
    serving_size: number;
    image_url?: string;
  }[];
  suggestions?: string[];
  timestamp: string;
}

export interface IngredientMatch {
  recipe: Recipe;
  matched_ingredients: string[];
  missing_ingredients: string[];
  match_percentage: number;
}
