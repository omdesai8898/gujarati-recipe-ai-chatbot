import axios from 'axios';
import { Recipe, ScaledRecipe, IngredientMatch, ChatMessage } from '../types/recipe';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const api = {
  // Recipes
  getRecipes: async (params?: {
    category?: string;
    difficulty?: string;
    is_jain?: boolean;
    is_vegan?: boolean;
    no_onion_garlic?: boolean;
    max_prep_time?: number;
    search?: string;
  }): Promise<{ total: number; recipes: Recipe[] }> => {
    const res = await apiClient.get('/api/recipes', { params });
    return res.data;
  },

  getRecipeById: async (recipeId: string): Promise<Recipe> => {
    const res = await apiClient.get(`/api/recipes/${recipeId}`);
    return res.data;
  },

  searchRecipes: async (q: string, category?: string, is_jain?: boolean): Promise<{ total: number; recipes: Recipe[] }> => {
    const res = await apiClient.get('/api/search', { params: { q, category, is_jain } });
    return res.data;
  },

  searchByIngredients: async (payload: {
    ingredients: string[];
    is_jain?: boolean;
    max_prep_time?: number;
  }): Promise<{ total_matches: number; matches: IngredientMatch[] }> => {
    const res = await apiClient.post('/api/ingredients/search', payload);
    return res.data;
  },

  recommendRecipes: async (payload: {
    meal_type?: string;
    max_prep_time?: number;
    difficulty?: string;
    dietary?: string;
    available_ingredients?: string[];
  }): Promise<Recipe[]> => {
    const res = await apiClient.post('/api/recommend', payload);
    return res.data;
  },

  scaleRecipe: async (recipeId: string, targetServings: number): Promise<ScaledRecipe> => {
    const res = await apiClient.post(`/api/recipes/scale`, null, {
      params: { recipe_id: recipeId, target_servings: targetServings }
    });
    return res.data;
  },

  // Chat
  sendChat: async (payload: {
    message: string;
    session_id?: string;
    language?: string;
    dietary_preference?: string;
  }) => {
    const res = await apiClient.post('/api/chat', payload);
    return res.data;
  },

  getChatHistory: async (sessionId?: string) => {
    const res = await apiClient.get('/api/chat/history', { params: { session_id: sessionId } });
    return res.data;
  },

  clearChat: async (sessionId: string) => {
    const res = await apiClient.delete(`/api/chat/history/${sessionId}`);
    return res.data;
  },

  // Favorites
  getFavorites: async (sessionId: string = 'default-user'): Promise<Recipe[]> => {
    const res = await apiClient.get('/api/favorites', { params: { session_id: sessionId } });
    return res.data;
  },

  addFavorite: async (recipeId: string, sessionId: string = 'default-user') => {
    const res = await apiClient.post('/api/favorites', { recipe_id: recipeId, session_id: sessionId });
    return res.data;
  },

  removeFavorite: async (recipeId: string, sessionId: string = 'default-user') => {
    const res = await apiClient.delete(`/api/favorites/${recipeId}`, { params: { session_id: sessionId } });
    return res.data;
  },

  checkHealth: async () => {
    const res = await apiClient.get('/api/health');
    return res.data;
  }
};
