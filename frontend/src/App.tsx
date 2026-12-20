import React, { useState, useEffect } from 'react';
import { Navbar } from './components/Navbar';
import { Footer } from './components/Footer';
import { LandingPage } from './pages/LandingPage';
import { ExplorerPage } from './pages/ExplorerPage';
import { ChatPage } from './pages/ChatPage';
import { RecipeDetailsPage } from './pages/RecipeDetailsPage';
import { FavoritesPage } from './pages/FavoritesPage';
import { AboutPage } from './pages/AboutPage';
import { Recipe } from './types/recipe';
import { api } from './services/api';
import { CheckCircle2, AlertCircle, Heart } from 'lucide-react';

export function App() {
  const [currentPage, setCurrentPage] = useState<string>('landing');
  const [recipes, setRecipes] = useState<Recipe[]>([]);
  const [favorites, setFavorites] = useState<string[]>([]);
  const [selectedRecipeId, setSelectedRecipeId] = useState<string | null>(null);
  const [selectedLanguage, setSelectedLanguage] = useState<string>('auto');
  const [toastMessage, setToastMessage] = useState<string | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  useEffect(() => {
    loadInitialData();
  }, []);

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 2500);
  };

  const loadInitialData = async () => {
    try {
      setLoading(true);
      const res = await api.getRecipes();
      setRecipes(res.recipes);

      // Fetch saved favorites
      try {
        const favRes = await api.getFavorites();
        setFavorites(favRes.map(r => r.id));
      } catch (favErr) {
        console.warn('Could not load favorites from API:', favErr);
      }
    } catch (e) {
      console.error('Failed to load recipes from backend:', e);
      showToast('Connecting to local recipes backend...');
    } finally {
      setLoading(false);
    }
  };

  const handleToggleFavorite = async (recipeId: string, e: React.MouseEvent) => {
    e.stopPropagation();
    const isFav = favorites.includes(recipeId);

    if (isFav) {
      setFavorites(prev => prev.filter(id => id !== recipeId));
      showToast('Removed from favorites');
      try {
        await api.removeFavorite(recipeId);
      } catch (err) {
        console.warn('Favorite API remove error');
      }
    } else {
      setFavorites(prev => [...prev, recipeId]);
      showToast('Saved to favorites! ❤️');
      try {
        await api.addFavorite(recipeId);
      } catch (err) {
        console.warn('Favorite API add error');
      }
    }
  };

  const handleSelectRecipe = (recipeId: string) => {
    setSelectedRecipeId(recipeId);
    setCurrentPage('details');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleNavigate = (page: string) => {
    setCurrentPage(page);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const activeRecipe = recipes.find(r => r.id === selectedRecipeId);

  return (
    <div className="min-h-screen flex flex-col bg-[#FCF9F4] text-[#1C1917] selection:bg-saffron-200 selection:text-saffron-900 font-sans">
      {/* Toast Notification */}
      {toastMessage && (
        <div className="fixed bottom-6 right-6 z-50 bg-[#1C1917] text-white px-4 py-3 rounded-2xl shadow-xl flex items-center gap-2.5 text-xs font-semibold animate-bounce">
          <CheckCircle2 className="w-4 h-4 text-emerald-400" />
          <span>{toastMessage}</span>
        </div>
      )}

      {/* Navigation */}
      <Navbar
        currentPage={currentPage}
        onNavigate={handleNavigate}
        favoritesCount={favorites.length}
        selectedLanguage={selectedLanguage}
        onLanguageChange={setSelectedLanguage}
      />

      {/* Main Content Router */}
      <main className="flex-1">
        {currentPage === 'landing' && (
          <LandingPage
            onNavigate={handleNavigate}
            recipes={recipes}
            favorites={favorites}
            onToggleFavorite={handleToggleFavorite}
            onSelectRecipe={handleSelectRecipe}
          />
        )}

        {currentPage === 'explorer' && (
          <ExplorerPage
            recipes={recipes}
            favorites={favorites}
            onToggleFavorite={handleToggleFavorite}
            onSelectRecipe={handleSelectRecipe}
          />
        )}

        {currentPage === 'chat' && (
          <ChatPage
            recipes={recipes}
            onSelectRecipe={handleSelectRecipe}
          />
        )}

        {currentPage === 'details' && activeRecipe && (
          <RecipeDetailsPage
            recipe={activeRecipe}
            allRecipes={recipes}
            isFavorite={favorites.includes(activeRecipe.id)}
            onToggleFavorite={handleToggleFavorite}
            onBack={() => handleNavigate('explorer')}
            onSelectRecipe={handleSelectRecipe}
          />
        )}

        {currentPage === 'favorites' && (
          <FavoritesPage
            favoriteIds={favorites}
            recipes={recipes}
            onToggleFavorite={handleToggleFavorite}
            onSelectRecipe={handleSelectRecipe}
            onNavigate={handleNavigate}
          />
        )}

        {currentPage === 'about' && <AboutPage />}
      </main>

      {/* Footer */}
      <Footer onNavigate={handleNavigate} />
    </div>
  );
}

export default App;
