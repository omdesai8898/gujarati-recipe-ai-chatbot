import React, { useState } from 'react';
import { ChefHat, Utensils, MessageSquare, Heart, Info, Menu, X, Globe } from 'lucide-react';

interface NavbarProps {
  currentPage: string;
  onNavigate: (page: string) => void;
  favoritesCount: number;
  selectedLanguage: string;
  onLanguageChange: (lang: string) => void;
}

export const Navbar: React.FC<NavbarProps> = ({
  currentPage,
  onNavigate,
  favoritesCount,
  selectedLanguage,
  onLanguageChange,
}) => {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const navItems = [
    { id: 'landing', label: 'Home', guLabel: 'મુખ્ય પૃષ્ઠ', icon: Utensils },
    { id: 'chat', label: 'AI Chatbot', guLabel: 'રસોઈ મિત્ર AI', icon: MessageSquare, badge: 'RAG' },
    { id: 'explorer', label: 'Recipe Explorer', guLabel: 'વાનગીઓ', icon: ChefHat },
    { id: 'favorites', label: 'Favorites', guLabel: 'મનપસંદ', icon: Heart, count: favoritesCount },
    { id: 'about', label: 'About', guLabel: 'વિશે', icon: Info },
  ];

  const handleNav = (id: string) => {
    onNavigate(id);
    setMobileMenuOpen(false);
  };

  return (
    <header className="sticky top-0 z-50 bg-[#FAF7F2]/95 backdrop-blur-md border-b border-[#E7E5E4] shadow-sm">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-20">
          {/* Logo & Brand */}
          <div
            onClick={() => handleNav('landing')}
            className="flex items-center gap-3 cursor-pointer group"
          >
            <div className="w-12 h-12 rounded-2xl bg-gradient-to-tr from-saffron-600 to-saffron-500 flex items-center justify-center text-white shadow-md shadow-saffron-600/20 group-hover:scale-105 transition-transform">
              <ChefHat className="w-7 h-7" />
            </div>
            <div>
              <div className="flex items-center gap-2">
                <span className="font-serif text-2xl font-bold text-charcoal-950 tracking-tight">
                  Rasoi Mitra
                </span>
                <span className="text-xs px-2 py-0.5 rounded-full bg-saffron-100 text-saffron-800 font-semibold border border-saffron-200">
                  AI
                </span>
              </div>
              <p className="text-xs text-charcoal-700 font-medium">
                રસોઈ મિત્ર • Gujarati Cooking Assistant
              </p>
            </div>
          </div>

          {/* Desktop Navigation */}
          <nav className="hidden md:flex items-center gap-1">
            {navItems.map((item) => {
              const Icon = item.icon;
              const isActive = currentPage === item.id;
              return (
                <button
                  key={item.id}
                  onClick={() => handleNav(item.id)}
                  className={`flex items-center gap-2 px-4 py-2.5 rounded-xl text-sm font-medium transition-all ${
                    isActive
                      ? 'bg-saffron-600 text-white shadow-sm shadow-saffron-600/30'
                      : 'text-charcoal-700 hover:text-saffron-600 hover:bg-[#F5EFEB]'
                  }`}
                >
                  <Icon className="w-4 h-4" />
                  <span>{item.label}</span>
                  {item.badge && (
                    <span
                      className={`text-[10px] font-bold px-1.5 py-0.2 rounded ${
                        isActive ? 'bg-white/20 text-white' : 'bg-saffron-100 text-saffron-700'
                      }`}
                    >
                      {item.badge}
                    </span>
                  )}
                  {item.count !== undefined && item.count > 0 && (
                    <span
                      className={`text-xs px-2 py-0.5 rounded-full font-bold ${
                        isActive ? 'bg-white text-saffron-600' : 'bg-saffron-600 text-white'
                      }`}
                    >
                      {item.count}
                    </span>
                  )}
                </button>
              );
            })}
          </nav>

          {/* Right Action: Language Selector & CTA */}
          <div className="hidden lg:flex items-center gap-3">
            <div className="flex items-center gap-1.5 bg-white border border-[#E7E5E4] rounded-xl px-2 py-1 shadow-sm">
              <Globe className="w-4 h-4 text-saffron-600" />
              <select
                value={selectedLanguage}
                onChange={(e) => onLanguageChange(e.target.value)}
                className="bg-transparent text-xs font-semibold text-charcoal-800 focus:outline-none cursor-pointer py-1"
              >
                <option value="auto">Auto-detect (ભાષા)</option>
                <option value="gu">ગુજરાતી (Gujarati)</option>
                <option value="hi">हिन्दी (Hindi)</option>
                <option value="en">English</option>
              </select>
            </div>

            <button
              onClick={() => handleNav('chat')}
              className="bg-gradient-to-r from-saffron-600 to-saffron-500 hover:from-saffron-700 hover:to-saffron-600 text-white text-sm font-semibold px-4 py-2.5 rounded-xl shadow-md shadow-saffron-600/20 hover:scale-[1.02] active:scale-[0.98] transition-all flex items-center gap-2"
            >
              <MessageSquare className="w-4 h-4" />
              <span>Ask AI Chef</span>
            </button>
          </div>

          {/* Mobile menu button */}
          <div className="flex md:hidden items-center gap-2">
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="p-2 rounded-xl text-charcoal-700 hover:bg-[#F5EFEB] transition-colors"
            >
              {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Drawer */}
      {mobileMenuOpen && (
        <div className="md:hidden border-t border-[#E7E5E4] bg-[#FAF7F2] px-4 pt-3 pb-6 space-y-2">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = currentPage === item.id;
            return (
              <button
                key={item.id}
                onClick={() => handleNav(item.id)}
                className={`w-full flex items-center justify-between px-4 py-3 rounded-xl text-base font-medium ${
                  isActive
                    ? 'bg-saffron-600 text-white'
                    : 'text-charcoal-700 hover:bg-[#F5EFEB]'
                }`}
              >
                <div className="flex items-center gap-3">
                  <Icon className="w-5 h-5" />
                  <span>{item.label}</span>
                </div>
                {item.count !== undefined && item.count > 0 && (
                  <span className="text-xs px-2 py-0.5 rounded-full font-bold bg-saffron-100 text-saffron-800">
                    {item.count}
                  </span>
                )}
              </button>
            );
          })}

          <div className="pt-3 border-t border-[#E7E5E4] flex items-center justify-between">
            <span className="text-xs font-medium text-charcoal-700">Language:</span>
            <select
              value={selectedLanguage}
              onChange={(e) => onLanguageChange(e.target.value)}
              className="bg-white border border-[#E7E5E4] text-xs font-semibold rounded-lg px-2 py-1.5"
            >
              <option value="auto">Auto-detect</option>
              <option value="gu">ગુજરાતી (Gujarati)</option>
              <option value="hi">हिन्दी (Hindi)</option>
              <option value="en">English</option>
            </select>
          </div>
        </div>
      )}
    </header>
  );
};
