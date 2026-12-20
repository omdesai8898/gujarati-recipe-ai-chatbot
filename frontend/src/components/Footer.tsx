import React from 'react';
import { ChefHat, Heart, Sparkles, BookOpen, ShieldCheck } from 'lucide-react';

interface FooterProps {
  onNavigate: (page: string) => void;
}

export const Footer: React.FC<FooterProps> = ({ onNavigate }) => {
  return (
    <footer className="bg-[#1C1917] text-[#FAF7F2] border-t border-[#31302D] pt-16 pb-12 mt-20">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-10 pb-12 border-b border-[#31302D]">
          {/* Brand Info */}
          <div className="md:col-span-1 space-y-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 rounded-xl bg-saffron-600 flex items-center justify-center text-white">
                <ChefHat className="w-6 h-6" />
              </div>
              <div>
                <h3 className="font-serif text-xl font-bold tracking-tight">Rasoi Mitra</h3>
                <p className="text-xs text-stone-400">રસોઈ મિત્ર AI</p>
              </div>
            </div>
            <p className="text-sm text-stone-400 leading-relaxed">
              Your personal Gujarati Cooking Assistant. Bridging authentic heritage culinary recipes with modern Retrieval-Augmented Generation (RAG) and Multilingual NLP.
            </p>
            <div className="flex items-center gap-2 text-xs text-saffron-400">
              <Sparkles className="w-4 h-4" />
              <span>30+ Curated Authentic Heritage Dishes</span>
            </div>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="font-semibold text-sm uppercase tracking-wider text-saffron-400 mb-4">
              Explore
            </h4>
            <ul className="space-y-2 text-sm text-stone-300">
              <li>
                <button onClick={() => onNavigate('explorer')} className="hover:text-white transition-colors">
                  All Recipes (30+)
                </button>
              </li>
              <li>
                <button onClick={() => onNavigate('chat')} className="hover:text-white transition-colors">
                  AI Chef Chatbot
                </button>
              </li>
              <li>
                <button onClick={() => onNavigate('explorer')} className="hover:text-white transition-colors">
                  Pantry Ingredient Matcher
                </button>
              </li>
              <li>
                <button onClick={() => onNavigate('favorites')} className="hover:text-white transition-colors">
                  Saved Favorites
                </button>
              </li>
              <li>
                <button onClick={() => onNavigate('about')} className="hover:text-white transition-colors">
                  System Architecture & Tech
                </button>
              </li>
            </ul>
          </div>

          {/* Dietary & Categories */}
          <div>
            <h4 className="font-semibold text-sm uppercase tracking-wider text-saffron-400 mb-4">
              Culinary Heritage
            </h4>
            <ul className="space-y-2 text-sm text-stone-300">
              <li>Surati Farsan (Locho, Khamani, Ghari)</li>
              <li>Kathiyawadi (Ringan No Olo, Rotlo)</li>
              <li>Royal Sweets (Mohanthal, Basundi)</li>
              <li>100% Shuddh Shakahari (Pure Veg)</li>
              <li>Strict Jain-Friendly (No Root Veggies)</li>
            </ul>
          </div>

          {/* Architecture Highlight */}
          <div className="bg-[#262422] p-5 rounded-2xl border border-[#3A3734] space-y-3">
            <div className="flex items-center gap-2 text-saffron-400 text-xs font-bold uppercase tracking-wider">
              <ShieldCheck className="w-4 h-4" />
              <span>AI/ML Portfolio Project</span>
            </div>
            <p className="text-xs text-stone-300 leading-relaxed">
              Designed with <strong>FastAPI</strong>, <strong>FAISS vector search</strong>, <strong>SentenceTransformers</strong> embeddings, and <strong>React + Vite + Tailwind CSS</strong>.
            </p>
            <div className="text-[11px] text-stone-400 pt-2 border-t border-[#3A3734]">
              Multilingual NLP: Native Gujarati, Hindi, English, and Romanized Gujlish.
            </div>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="pt-8 flex flex-col sm:flex-row items-center justify-between text-xs text-stone-400 gap-4">
          <p>© 2026 Gujarati Recipe AI Chatbot (Rasoi Mitra). All rights reserved.</p>
          <div className="flex items-center gap-1">
            <span>Made with</span>
            <Heart className="w-3.5 h-3.5 text-red-500 fill-current" />
            <span>for Gujarati culinary heritage and AI/ML innovation.</span>
          </div>
        </div>
      </div>
    </footer>
  );
};
