import React, { useState } from 'react';
import { Sparkles, MessageSquare, Search, ArrowRight, Clock, Users, ShieldCheck, Heart } from 'lucide-react';
import { Recipe } from '../types/recipe';
import { RecipeCard } from '../components/RecipeCard';

interface LandingPageProps {
  onNavigate: (page: string) => void;
  recipes: Recipe[];
  favorites: string[];
  onToggleFavorite: (id: string, e: React.MouseEvent) => void;
  onSelectRecipe: (id: string) => void;
}

export const LandingPage: React.FC<LandingPageProps> = ({
  onNavigate,
  recipes,
  favorites,
  onToggleFavorite,
  onSelectRecipe,
}) => {
  const [searchTerm, setSearchTerm] = useState('');

  const featuredRecipes = recipes.filter(r =>
    ['surti-locho', 'gujarati-undhiyu', 'khaman-dhokla', 'khandvi', 'handvo', 'dal-dhokli'].includes(r.id)
  );

  const categories = [
    { title: 'Farsan & Snacks', gu: 'ફરસાણ', count: '10+ dishes', icon: '🥟', filter: 'Farsan' },
    { title: 'Shaak & Curries', gu: 'શાક', count: '8+ dishes', icon: '🍲', filter: 'Shaak' },
    { title: 'Kathiyawadi Specials', gu: 'કાઠિયાવાડી', count: '6+ dishes', icon: '🌶️', filter: 'Kathiyawadi' },
    { title: 'Gujarati Mithai', gu: 'મીઠાઈ', count: '6+ dishes', icon: '🍯', filter: 'Mithai' },
    { title: 'Rotli & Thepla', gu: 'રોટલી / થેપલા', count: '4+ dishes', icon: '🫓', filter: 'Rotli' },
    { title: 'Dal & Kadhi', gu: 'દાળ અને કઢી', count: '4+ dishes', icon: '🥣', filter: 'Dal' },
  ];

  const handleQuickSearch = (term: string) => {
    onNavigate('explorer');
  };

  return (
    <div className="space-y-20 pb-16">
      {/* Hero Section */}
      <section className="relative overflow-hidden pt-8 pb-16 lg:py-24">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
            {/* Left Column: Headlines & CTA */}
            <div className="lg:col-span-7 space-y-8">
              <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-saffron-50 border border-saffron-200 text-saffron-800 text-xs font-semibold shadow-xs">
                <Sparkles className="w-4 h-4 text-saffron-600" />
                <span>Powered by Culinary RAG • 100% Shuddh Shakahari & Jain Friendly</span>
              </div>

              <div className="space-y-4">
                <h1 className="font-serif text-4xl sm:text-5xl lg:text-6xl font-bold text-charcoal-950 leading-[1.15] tracking-tight">
                  Discover the Taste of Gujarat with{' '}
                  <span className="text-saffron-600 underline decoration-saffron-300 decoration-wavy underline-offset-8">
                    AI
                  </span>
                </h1>
                <p className="font-sans text-lg sm:text-xl text-saffron-800 font-semibold">
                  સ્વાદિષ્ટ ઘરની રસોઈ હવે આંગળીના ટેરવે
                </p>
                <p className="text-base text-charcoal-700 max-w-xl leading-relaxed">
                  Explore 30+ authentic vegetarian Gujarati recipes, ask cooking questions in native Gujarati, Hindi, or English, find dishes from your pantry ingredients, and adjust servings dynamically.
                </p>
              </div>

              {/* Quick Search Bar */}
              <div className="max-w-xl space-y-3">
                <div className="relative flex items-center bg-white rounded-2xl p-2 border border-[#E7E5E4] shadow-warm-md focus-within:ring-2 focus-within:ring-saffron-600/20 focus-within:border-saffron-600 transition-all">
                  <Search className="w-5 h-5 text-stone-400 ml-3 shrink-0" />
                  <input
                    type="text"
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    onKeyDown={(e) => {
                      if (e.key === 'Enter') {
                        onNavigate('explorer');
                      }
                    }}
                    placeholder="Search Surti Locho, Undhiyu, Thepla, Jain recipes..."
                    className="w-full px-3 py-2 text-sm text-charcoal-900 placeholder:text-stone-400 focus:outline-none bg-transparent"
                  />
                  <button
                    onClick={() => onNavigate('explorer')}
                    className="bg-saffron-600 hover:bg-saffron-700 text-white text-xs font-semibold px-5 py-2.5 rounded-xl shrink-0 transition-colors shadow-sm"
                  >
                    Search
                  </button>
                </div>

                {/* Popular Search Tags */}
                <div className="flex flex-wrap items-center gap-2 text-xs">
                  <span className="text-stone-400 font-medium">Trending:</span>
                  {['Surti Locho', 'Undhiyu', 'Thepla', 'Jain Dhokla', 'Khandvi', 'Handvo'].map((tag) => (
                    <button
                      key={tag}
                      onClick={() => handleQuickSearch(tag)}
                      className="bg-white hover:bg-saffron-50 border border-[#E7E5E4] hover:border-saffron-200 text-charcoal-700 px-2.5 py-1 rounded-lg transition-all"
                    >
                      {tag}
                    </button>
                  ))}
                </div>
              </div>

              {/* Action Buttons */}
              <div className="flex flex-wrap items-center gap-4 pt-2">
                <button
                  onClick={() => onNavigate('chat')}
                  className="bg-saffron-600 hover:bg-saffron-700 text-white font-semibold text-base px-7 py-3.5 rounded-2xl shadow-lg shadow-saffron-600/25 hover:scale-[1.02] active:scale-[0.98] transition-all flex items-center gap-3"
                >
                  <MessageSquare className="w-5 h-5" />
                  <span>Start Cooking with AI Assistant</span>
                </button>

                <button
                  onClick={() => onNavigate('explorer')}
                  className="bg-white hover:bg-stone-50 text-charcoal-900 border border-[#E7E5E4] font-semibold text-base px-6 py-3.5 rounded-2xl shadow-sm hover:border-stone-400 transition-all flex items-center gap-2"
                >
                  <span>Browse 30+ Recipes</span>
                  <ArrowRight className="w-4 h-4 text-stone-500" />
                </button>
              </div>

              {/* Trust badges */}
              <div className="pt-4 border-t border-[#E7E5E4] grid grid-cols-3 gap-4 text-xs text-charcoal-700">
                <div className="flex items-center gap-2">
                  <ShieldCheck className="w-4 h-4 text-herb-700" />
                  <span>100% Pure Vegetarian</span>
                </div>
                <div className="flex items-center gap-2">
                  <Sparkles className="w-4 h-4 text-saffron-600" />
                  <span>3 Languages Supported</span>
                </div>
                <div className="flex items-center gap-2">
                  <Users className="w-4 h-4 text-saffron-700" />
                  <span>Dynamic Serving Scaler</span>
                </div>
              </div>
            </div>

            {/* Right Column: Hero Visual Showcase */}
            <div className="lg:col-span-5 relative">
              <div className="relative mx-auto max-w-md lg:max-w-none">
                {/* Main Showcase Card */}
                <div className="relative rounded-3xl overflow-hidden border border-[#E7E5E4] shadow-warm-lg bg-white p-3">
                  <div className="relative h-96 w-full rounded-2xl overflow-hidden">
                    <img
                      src="https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
                      alt="Gujarati Undhiyu"
                      className="w-full h-full object-cover"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent" />

                    <div className="absolute bottom-4 left-4 right-4 text-white">
                      <span className="text-xs font-semibold px-2.5 py-1 rounded-full bg-saffron-600 text-white mb-2 inline-block">
                        Featured Winter Heritage Special
                      </span>
                      <h3 className="font-serif text-2xl font-bold">
                        Authentic Surti Undhiyu
                      </h3>
                      <p className="text-xs text-stone-200 mt-1">
                        સુરતી ઊંધિયું • Slow cooked in earthen pots with fresh winter papdi & fenugreek muthias
                      </p>
                    </div>
                  </div>

                  {/* Floating AI Query Mock Bubble */}
                  <div className="mt-3 p-4 bg-[#FAF7F2] rounded-2xl border border-[#E7E5E4] flex items-center justify-between gap-3">
                    <div className="flex items-center gap-3">
                      <div className="w-9 h-9 rounded-xl bg-saffron-600 flex items-center justify-center text-white shrink-0">
                        <MessageSquare className="w-4 h-4" />
                      </div>
                      <div className="text-xs">
                        <p className="font-bold text-charcoal-950">Ask in Gujarati:</p>
                        <p className="text-charcoal-700">“ઊંધિયા માટે મેથીના મુઠિયા કેવી રીતે બનાવવા?”</p>
                      </div>
                    </div>
                    <button
                      onClick={() => onNavigate('chat')}
                      className="text-xs font-bold text-saffron-700 hover:text-saffron-800 whitespace-nowrap"
                    >
                      Ask AI →
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Popular Categories Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center space-y-3 mb-12">
          <h2 className="font-serif text-3xl sm:text-4xl font-bold text-charcoal-950">
            Popular Recipe Categories
          </h2>
          <p className="text-xs font-semibold text-saffron-700 font-sans tracking-wide">
            લોકપ્રિય વાનગી શ્રેણીઓ
          </p>
          <p className="text-sm text-charcoal-700 max-w-xl mx-auto">
            From crispy afternoon farsan to comforting Sunday dals and royal festive sweets.
          </p>
        </div>

        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
          {categories.map((cat, idx) => (
            <div
              key={idx}
              onClick={() => onNavigate('explorer')}
              className="bg-white rounded-2xl p-5 border border-[#E7E5E4] hover:border-saffron-300 hover:shadow-warm-md hover:-translate-y-1 transition-all text-center cursor-pointer group"
            >
              <div className="text-3xl mb-3">{cat.icon}</div>
              <h3 className="font-serif font-bold text-sm text-charcoal-950 group-hover:text-saffron-600 transition-colors">
                {cat.title}
              </h3>
              <p className="text-xs text-saffron-800 font-sans mt-0.5">{cat.gu}</p>
              <span className="inline-block text-[11px] text-stone-400 mt-2">
                {cat.count}
              </span>
            </div>
          ))}
        </div>
      </section>

      {/* Featured Gujarati Dishes Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-10">
          <div>
            <h2 className="font-serif text-3xl font-bold text-charcoal-950">
              Signature Gujarati Dishes
            </h2>
            <p className="text-xs font-semibold text-saffron-700 mt-1">
              મનગમતી પરંપરાગત વાનગીઓ
            </p>
            <p className="text-sm text-charcoal-700 mt-1">
              Handcrafted recipes tested and refined for modern home chefs.
            </p>
          </div>

          <button
            onClick={() => onNavigate('explorer')}
            className="text-sm font-semibold text-saffron-600 hover:text-saffron-700 flex items-center gap-1.5 self-start sm:self-auto"
          >
            <span>View all 30+ recipes</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {featuredRecipes.map((recipe) => (
            <RecipeCard
              key={recipe.id}
              recipe={recipe}
              isFavorite={favorites.includes(recipe.id)}
              onToggleFavorite={onToggleFavorite}
              onSelect={onSelectRecipe}
            />
          ))}
        </div>
      </section>

      {/* AI Assistant Spotlight Banner */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-gradient-to-r from-saffron-700 via-saffron-600 to-amber-600 rounded-3xl p-8 sm:p-12 text-white shadow-xl relative overflow-hidden">
          <div className="relative z-10 max-w-2xl space-y-6">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/20 backdrop-blur-md text-xs font-bold">
              <Sparkles className="w-4 h-4" />
              <span>Meet Rasoi Mitra (રસોઈ મિત્ર AI)</span>
            </div>

            <h2 className="font-serif text-3xl sm:text-4xl font-bold leading-tight">
              Have a cooking dilemma? Ask your personal Gujarati AI Chef.
            </h2>

            <p className="text-white/90 text-sm leading-relaxed">
              "How to make Surti Locho?", "What can I cook using besan and yogurt?", or ask in Romanized Gujlish: "Locho kem banavvo?". Powered by FAISS semantic search and live multilingual intelligence.
            </p>

            <div className="flex flex-wrap items-center gap-3 pt-2">
              <button
                onClick={() => onNavigate('chat')}
                className="bg-white text-saffron-800 hover:bg-stone-100 font-bold text-sm px-6 py-3 rounded-xl shadow-md transition-all flex items-center gap-2"
              >
                <MessageSquare className="w-4 h-4 text-saffron-600" />
                <span>Chat with AI Chef Now</span>
              </button>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};
