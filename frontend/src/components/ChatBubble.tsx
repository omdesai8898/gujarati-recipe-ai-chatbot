import React from 'react';
import { ChefHat, User, Sparkles, Clock, Users, ArrowRight } from 'lucide-react';
import { ChatMessage } from '../types/recipe';

interface ChatBubbleProps {
  message: ChatMessage;
  onSelectRecipe?: (recipeId: string) => void;
  onSelectSuggestion?: (suggestion: string) => void;
}

export const ChatBubble: React.FC<ChatBubbleProps> = ({
  message,
  onSelectRecipe,
  onSelectSuggestion,
}) => {
  const isUser = message.role === 'user';

  return (
    <div className={`flex gap-3.5 ${isUser ? 'justify-end' : 'justify-start'} max-w-4xl mx-auto w-full`}>
      {/* Assistant Avatar */}
      {!isUser && (
        <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-saffron-600 to-amber-500 flex items-center justify-center text-white shrink-0 shadow-sm mt-1">
          <ChefHat className="w-5 h-5" />
        </div>
      )}

      {/* Bubble Container */}
      <div className={`flex flex-col space-y-2 max-w-[85%] ${isUser ? 'items-end' : 'items-start'}`}>
        {/* User transliteration badge */}
        {!isUser && message.is_transliterated && message.transliterated_gujarati && (
          <div className="flex items-center gap-1.5 text-xs bg-amber-50 text-amber-800 border border-amber-200 px-3 py-1 rounded-full">
            <Sparkles className="w-3.5 h-3.5 text-amber-600" />
            <span>Transliteration:</span>
            <span className="font-bold font-sans">
              "{message.transliterated_gujarati}"
            </span>
          </div>
        )}

        <div
          className={`p-4 sm:p-5 rounded-2xl text-sm leading-relaxed shadow-warm-sm ${
            isUser
              ? 'bg-saffron-600 text-white rounded-br-xs'
              : 'bg-white text-charcoal-900 border border-[#E7E5E4] rounded-bl-xs'
          }`}
        >
          {/* Main message text */}
          <div className="whitespace-pre-wrap font-sans space-y-2 prose-sm">
            {message.content}
          </div>

          {/* Embedded Recipe Cards in Assistant message */}
          {!isUser && message.recipe_cards && message.recipe_cards.length > 0 && (
            <div className="pt-4 mt-4 border-t border-[#F0EDE9] space-y-3">
              <span className="text-[11px] font-bold uppercase tracking-wider text-saffron-700">
                Referenced Authentic Dishes:
              </span>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                {message.recipe_cards.map((rc) => (
                  <div
                    key={rc.id}
                    onClick={() => onSelectRecipe && onSelectRecipe(rc.id)}
                    className="p-3 rounded-xl bg-[#FAF7F2] border border-[#E7E5E4] hover:border-saffron-300 hover:bg-[#F5EFEB] cursor-pointer transition-all flex items-center justify-between gap-3 group"
                  >
                    <div>
                      <h4 className="font-serif font-bold text-charcoal-950 text-sm group-hover:text-saffron-600 transition-colors">
                        {rc.english_name}
                      </h4>
                      <div className="flex items-center gap-2 text-[11px] text-charcoal-700 mt-0.5">
                        <span className="font-sans font-semibold text-saffron-800">{rc.gujarati_name}</span>
                        <span>•</span>
                        <span>{rc.category}</span>
                      </div>
                    </div>
                    <ArrowRight className="w-4 h-4 text-stone-400 group-hover:text-saffron-600 group-hover:translate-x-0.5 transition-all shrink-0" />
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* Suggestion Chips */}
        {!isUser && message.suggestions && message.suggestions.length > 0 && (
          <div className="flex flex-wrap gap-1.5 pt-1">
            {message.suggestions.map((sug, idx) => (
              <button
                key={idx}
                onClick={() => onSelectSuggestion && onSelectSuggestion(sug)}
                className="text-xs bg-[#FAF7F2] hover:bg-saffron-50 border border-[#E7E5E4] hover:border-saffron-300 text-charcoal-800 px-3 py-1.5 rounded-full transition-all"
              >
                💬 {sug}
              </button>
            ))}
          </div>
        )}

        <span className="text-[10px] text-stone-400 px-1">
          {message.timestamp}
        </span>
      </div>

      {/* User Avatar */}
      {isUser && (
        <div className="w-9 h-9 rounded-xl bg-charcoal-800 flex items-center justify-center text-white shrink-0 shadow-sm mt-1">
          <User className="w-5 h-5" />
        </div>
      )}
    </div>
  );
};
