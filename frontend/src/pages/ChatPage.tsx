import React, { useState, useEffect, useRef } from 'react';
import { Send, Plus, Trash2, Sparkles, ChefHat, MessageSquare, Globe, AlertCircle, CornerDownLeft } from 'lucide-react';
import { ChatMessage, Recipe } from '../types/recipe';
import { ChatBubble } from '../components/ChatBubble';
import { api } from '../services/api';

interface ChatPageProps {
  onSelectRecipe: (recipeId: string) => void;
  recipes: Recipe[];
}

interface ChatSession {
  id: string;
  title: string;
  created_at?: string;
}

const DEFAULT_SUGGESTIONS = [
  'How to make Surti Locho?',
  'What ingredients are required for Sev Khamani?',
  'How do I prepare authentic Gujarati Undhiyu?',
  'Locho kem banavvo?',
  'Suggest a quick Gujarati breakfast',
  'What can I cook using potatoes, tomatoes and onions?',
  'Jain recipe for Khaman Dhokla without root veggies',
  'Convert recipe for 6 people'
];

export const ChatPage: React.FC<ChatPageProps> = ({ onSelectRecipe }) => {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [inputMessage, setInputMessage] = useState('');
  const [selectedLanguage, setSelectedLanguage] = useState('auto');
  const [dietaryPref, setDietaryPref] = useState('all');
  const [sessionId, setSessionId] = useState<string>(() => 'session-' + Date.now());
  const [sessions, setSessions] = useState<ChatSession[]>([]);
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Load chat history on mount
  useEffect(() => {
    loadSessions();
    // Add warm welcome message
    setMessages([
      {
        id: 'welcome-1',
        role: 'assistant',
        content: `નમસ્તે! Welcome to **Rasoi Mitra (રસોઈ મિત્ર)** — Your Personal Gujarati Cooking Assistant.

I am trained on authentic Gujarati culinary traditions, covering 30+ heritage dishes from Surat, Kathiyawad, and Ahmedabad.

You can ask me questions in **English**, **ગુજરાતી (Gujarati)**, **हिन्दी (Hindi)**, or even type Gujarati in English letters (**Gujlish** e.g. *"Locho kem banavvo?"*).

How can I help you cook today?`,
        language: 'en',
        suggestions: [
          'How to make Surti Locho?',
          'Authentic Gujarati Undhiyu recipe',
          'Locho kem banavvo?'
        ],
        timestamp: 'Just now'
      }
    ]);
  }, []);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  const loadSessions = async () => {
    try {
      const history = await api.getChatHistory();
      if (Array.isArray(history)) {
        setSessions(history);
      }
    } catch (e) {
      console.warn('Could not load chat sessions list:', e);
    }
  };

  const handleSend = async (textToSend?: string) => {
    const text = (textToSend || inputMessage).trim();
    if (!text || loading) return;

    const userMsg: ChatMessage = {
      id: 'msg-' + Date.now(),
      role: 'user',
      content: text,
      language: selectedLanguage,
      timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    };

    setMessages(prev => [...prev, userMsg]);
    setInputMessage('');
    setLoading(true);

    try {
      const res = await api.sendChat({
        message: text,
        session_id: sessionId,
        language: selectedLanguage,
        dietary_preference: dietaryPref
      });

      const assistantMsg: ChatMessage = {
        id: 'bot-' + Date.now(),
        role: 'assistant',
        content: res.message,
        language: res.detected_language,
        is_transliterated: res.is_transliterated,
        transliterated_gujarati: res.transliterated_gujarati,
        recipe_cards: res.recipe_cards,
        suggestions: res.suggestions,
        timestamp: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
      };

      setMessages(prev => [...prev, assistantMsg]);
      loadSessions();
    } catch (error) {
      console.error('Chat error:', error);
      const errorMsg: ChatMessage = {
        id: 'err-' + Date.now(),
        role: 'assistant',
        content: `I encountered an issue connecting to the cooking engine. Please make sure the backend is running at http://localhost:8000.`,
        language: 'en',
        timestamp: 'Error'
      };
      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
  };

  const handleNewChat = () => {
    const newId = 'session-' + Date.now();
    setSessionId(newId);
    setMessages([
      {
        id: 'welcome-new',
        role: 'assistant',
        content: `Starting a fresh culinary session! What Gujarati dish would you like to explore?`,
        language: 'en',
        suggestions: ['Suggest a Gujarati dinner', 'Khandvi recipe tips', 'Sev Tameta Nu Shaak'],
        timestamp: 'Just now'
      }
    ]);
  };

  const handleClearHistory = async () => {
    if (confirm('Clear the current conversation?')) {
      try {
        await api.clearChat(sessionId);
      } catch (e) {
        // ignore
      }
      handleNewChat();
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 h-[calc(100vh-140px)] min-h-[620px] flex gap-6">
      {/* Left Sidebar: Chat History */}
      <aside className="hidden lg:flex flex-col w-72 bg-white rounded-3xl border border-[#E7E5E4] p-4 shadow-warm-sm shrink-0 justify-between">
        <div className="space-y-4">
          <div className="flex items-center justify-between px-2">
            <span className="font-serif text-base font-bold text-charcoal-950 flex items-center gap-2">
              <MessageSquare className="w-4 h-4 text-saffron-600" />
              <span>Chat Sessions</span>
            </span>
            <button
              onClick={handleNewChat}
              className="p-1.5 rounded-xl bg-saffron-50 hover:bg-saffron-100 text-saffron-700 transition-colors"
              title="New Chat"
            >
              <Plus className="w-4 h-4" />
            </button>
          </div>

          <button
            onClick={handleNewChat}
            className="w-full flex items-center justify-center gap-2 py-2.5 px-4 rounded-xl border border-dashed border-saffron-300 text-saffron-700 font-semibold text-xs hover:bg-saffron-50 transition-colors"
          >
            <Plus className="w-4 h-4" />
            <span>New Cooking Chat</span>
          </button>

          <div className="space-y-1.5 max-h-[360px] overflow-y-auto pr-1">
            <span className="text-[10px] font-bold uppercase tracking-wider text-charcoal-700 px-2 block">
              Recent Conversations:
            </span>
            {sessions.length > 0 ? (
              sessions.map((s) => (
                <div
                  key={s.id}
                  onClick={() => setSessionId(s.id)}
                  className={`p-2.5 rounded-xl text-xs cursor-pointer truncate transition-all ${
                    sessionId === s.id
                      ? 'bg-saffron-100/70 text-saffron-900 font-semibold border border-saffron-200'
                      : 'text-charcoal-700 hover:bg-[#FAF7F2]'
                  }`}
                >
                  {s.title || 'Cooking Session'}
                </div>
              ))
            ) : (
              <p className="text-xs text-charcoal-700 px-2 py-4 italic">
                Active session running.
              </p>
            )}
          </div>
        </div>

        {/* Clear History Button */}
        <div className="pt-3 border-t border-[#F0EDE9]">
          <button
            onClick={handleClearHistory}
            className="w-full flex items-center justify-center gap-2 text-xs font-semibold text-stone-500 hover:text-rose-600 py-2 rounded-xl hover:bg-rose-50 transition-colors"
          >
            <Trash2 className="w-3.5 h-3.5" />
            <span>Clear Current Chat</span>
          </button>
        </div>
      </aside>

      {/* Main Chat Area */}
      <div className="flex-1 flex flex-col bg-white rounded-3xl border border-[#E7E5E4] shadow-warm-sm overflow-hidden">
        {/* Top Chat Subheader */}
        <div className="px-6 py-4 border-b border-[#E7E5E4] bg-[#FAF7F2] flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-2xl bg-gradient-to-tr from-saffron-600 to-amber-500 flex items-center justify-center text-white shadow-sm">
              <ChefHat className="w-5 h-5" />
            </div>
            <div>
              <div className="flex items-center gap-2">
                <h2 className="font-serif font-bold text-base text-charcoal-950">
                  Chef Mitra AI
                </h2>
                <span className="flex items-center gap-1 text-[11px] font-semibold px-2 py-0.5 rounded-full bg-emerald-100 text-herb-800">
                  <span className="w-1.5 h-1.5 rounded-full bg-herb-600 animate-pulse" />
                  RAG Knowledge Base Active
                </span>
              </div>
              <p className="text-[11px] text-charcoal-700">
                30 Authentic Gujarati Recipes Indexed • FAISS Semantic Retrieval
              </p>
            </div>
          </div>

          {/* Quick Language & Dietary Selector */}
          <div className="flex items-center gap-2">
            <select
              value={selectedLanguage}
              onChange={(e) => setSelectedLanguage(e.target.value)}
              className="text-xs font-semibold bg-white border border-[#E7E5E4] rounded-xl px-2.5 py-1.5 text-charcoal-800 focus:outline-none"
            >
              <option value="auto">Auto-detect (ભાષા)</option>
              <option value="gu">ગુજરાતી (Gujarati)</option>
              <option value="hi">हिन्दी (Hindi)</option>
              <option value="en">English</option>
            </select>

            <select
              value={dietaryPref}
              onChange={(e) => setDietaryPref(e.target.value)}
              className="text-xs font-semibold bg-white border border-[#E7E5E4] rounded-xl px-2.5 py-1.5 text-charcoal-800 focus:outline-none"
            >
              <option value="all">All Diets</option>
              <option value="jain">🪷 Jain Only</option>
              <option value="vegan">🌱 Vegan</option>
            </select>
          </div>
        </div>

        {/* Messages Feed */}
        <div className="flex-1 overflow-y-auto p-4 sm:p-6 space-y-6 bg-[#FCF9F4]">
          {messages.map((msg) => (
            <ChatBubble
              key={msg.id}
              message={msg}
              onSelectRecipe={onSelectRecipe}
              onSelectSuggestion={(sug) => handleSend(sug)}
            />
          ))}

          {/* Loading Animation Bubble */}
          {loading && (
            <div className="flex gap-3.5 max-w-4xl mx-auto w-full">
              <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-saffron-600 to-amber-500 flex items-center justify-center text-white shrink-0 mt-1 shadow-sm">
                <ChefHat className="w-5 h-5 animate-bounce" />
              </div>
              <div className="bg-white border border-[#E7E5E4] p-4 rounded-2xl rounded-bl-xs shadow-warm-sm flex items-center gap-3">
                <div className="flex items-center gap-1.5">
                  <span className="w-2 h-2 rounded-full bg-saffron-600 animate-ping" />
                  <span className="w-2 h-2 rounded-full bg-saffron-500 animate-ping delay-100" />
                  <span className="w-2 h-2 rounded-full bg-saffron-400 animate-ping delay-200" />
                </div>
                <span className="text-xs font-semibold text-charcoal-700">
                  Retrieving authentic recipe knowledge & cooking tips...
                </span>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {/* Suggested Prompts Shelf */}
        <div className="px-6 py-2.5 bg-white border-t border-[#F0EDE9] overflow-x-auto whitespace-nowrap flex items-center gap-2">
          <span className="text-[11px] font-bold text-stone-400 uppercase tracking-wider shrink-0">
            Suggested:
          </span>
          {DEFAULT_SUGGESTIONS.map((sug, i) => (
            <button
              key={i}
              onClick={() => handleSend(sug)}
              className="text-xs bg-[#FAF7F2] hover:bg-saffron-50 border border-[#E7E5E4] hover:border-saffron-300 text-charcoal-700 px-3 py-1 rounded-full transition-all shrink-0"
            >
              {sug}
            </button>
          ))}
        </div>

        {/* Input Bar */}
        <div className="p-4 bg-white border-t border-[#E7E5E4]">
          <form
            onSubmit={(e) => {
              e.preventDefault();
              handleSend();
            }}
            className="flex items-center gap-3 bg-[#FAF7F2] rounded-2xl p-2 border border-[#E7E5E4] focus-within:ring-2 focus-within:ring-saffron-600/20 focus-within:border-saffron-600 transition-all"
          >
            <input
              type="text"
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              placeholder="Ask anything about Gujarati cooking (e.g. 'Locho kem banavvo?', 'How to make Undhiyu?')..."
              className="flex-1 bg-transparent px-3 py-2 text-sm text-charcoal-900 placeholder:text-stone-400 focus:outline-none"
            />

            <button
              type="submit"
              disabled={!inputMessage.trim() || loading}
              className="bg-saffron-600 hover:bg-saffron-700 disabled:opacity-40 text-white p-2.5 rounded-xl shadow-md shadow-saffron-600/20 transition-all shrink-0"
              title="Send Message"
            >
              <Send className="w-4 h-4" />
            </button>
          </form>
          <div className="flex items-center justify-between text-[11px] text-stone-400 pt-2 px-1">
            <span>Supports Gujarati, Hindi, English, and Romanized Gujarati (Gujlish).</span>
            <span>Press Enter to send</span>
          </div>
        </div>
      </div>
    </div>
  );
};
