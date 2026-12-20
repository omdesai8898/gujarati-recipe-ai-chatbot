import React from 'react';
import { ChefHat, Database, Cpu, Globe, Search, Layers, ShieldCheck, Sparkles, Code2, BookOpen } from 'lucide-react';

export const AboutPage: React.FC = () => {
  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-16">
      {/* Hero Header */}
      <div className="text-center space-y-4 max-w-3xl mx-auto">
        <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-saffron-50 border border-saffron-200 text-saffron-800 text-xs font-semibold">
          <Sparkles className="w-4 h-4 text-saffron-600" />
          <span>AI/ML Engineering Portfolio Project</span>
        </div>

        <h1 className="font-serif text-4xl sm:text-5xl font-bold text-charcoal-950 tracking-tight">
          About Rasoi Mitra AI
        </h1>

        <p className="font-sans text-base text-saffron-700 font-semibold">
          રસોઈ મિત્ર — Your Personal Gujarati Cooking Assistant
        </p>

        <p className="text-sm sm:text-base text-charcoal-700 leading-relaxed">
          Rasoi Mitra bridges centuries-old Gujarati culinary heritage with state-of-the-art Retrieval-Augmented Generation (RAG), vector similarity search, and multilingual Natural Language Processing.
        </p>
      </div>

      {/* Architecture Pillars */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white rounded-3xl p-6 border border-[#E7E5E4] shadow-warm-sm space-y-4">
          <div className="w-12 h-12 rounded-2xl bg-saffron-50 border border-saffron-200 flex items-center justify-center text-saffron-600">
            <Database className="w-6 h-6" />
          </div>
          <h3 className="font-serif text-xl font-bold text-charcoal-950">
            FAISS Vector Database
          </h3>
          <p className="text-xs text-charcoal-700 leading-relaxed">
            All 30 authentic Gujarati recipes are chunked with rich metadata (ingredients, steps, regional style) and indexed using <strong>Facebook AI Similarity Search (FAISS)</strong> via inner-product cosine similarity.
          </p>
        </div>

        <div className="bg-white rounded-3xl p-6 border border-[#E7E5E4] shadow-warm-sm space-y-4">
          <div className="w-12 h-12 rounded-2xl bg-herb-50 border border-herb-200 flex items-center justify-center text-herb-700">
            <Globe className="w-6 h-6" />
          </div>
          <h3 className="font-serif text-xl font-bold text-charcoal-950">
            Multilingual NLP & Gujlish
          </h3>
          <p className="text-xs text-charcoal-700 leading-relaxed">
            Supports native <strong>Gujarati (ગુજરાતી)</strong>, <strong>Hindi (हिन्दी)</strong>, and <strong>English</strong>. Features a custom phonetic transliteration engine that understands Romanized Gujarati like <em>"Locho kem banavvo?"</em>.
          </p>
        </div>

        <div className="bg-white rounded-3xl p-6 border border-[#E7E5E4] shadow-warm-sm space-y-4">
          <div className="w-12 h-12 rounded-2xl bg-amber-50 border border-amber-200 flex items-center justify-center text-amber-700">
            <Cpu className="w-6 h-6" />
          </div>
          <h3 className="font-serif text-xl font-bold text-charcoal-950">
            Configurable LLM & Grounding
          </h3>
          <p className="text-xs text-charcoal-700 leading-relaxed">
            Seamlessly integrates with <strong>Google Gemini API (gemini-2.5-flash)</strong> or any modern LLM provider with fallback grounding, strictly preventing hallucinations and adhering to a 9-point structured recipe response schema.
          </p>
        </div>
      </div>

      {/* RAG Workflow Breakdown */}
      <div className="bg-white rounded-3xl border border-[#E7E5E4] p-8 shadow-warm-sm space-y-6">
        <div className="border-b border-[#F0EDE9] pb-4">
          <h2 className="font-serif text-2xl font-bold text-charcoal-950 flex items-center gap-2">
            <Layers className="w-6 h-6 text-saffron-600" />
            <span>End-to-End RAG Workflow</span>
          </h2>
          <p className="text-xs text-charcoal-700 mt-1">
            How Rasoi Mitra answers your cooking questions with 100% precision.
          </p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <div className="bg-[#FAF7F2] p-4 rounded-2xl border border-[#E7E5E4] space-y-2">
            <span className="w-6 h-6 rounded-full bg-saffron-600 text-white font-bold text-xs flex items-center justify-center">
              1
            </span>
            <h4 className="font-bold text-sm text-charcoal-950">Query Normalization</h4>
            <p className="text-xs text-charcoal-700">
              Detects language (Gujarati, Hindi, English) and transliterates Romanized Gujlish phonetics.
            </p>
          </div>

          <div className="bg-[#FAF7F2] p-4 rounded-2xl border border-[#E7E5E4] space-y-2">
            <span className="w-6 h-6 rounded-full bg-saffron-600 text-white font-bold text-xs flex items-center justify-center">
              2
            </span>
            <h4 className="font-bold text-sm text-charcoal-950">Semantic Embedding</h4>
            <p className="text-xs text-charcoal-700">
              Generates dense L2-normalized vector embeddings using SentenceTransformers (all-MiniLM-L6-v2).
            </p>
          </div>

          <div className="bg-[#FAF7F2] p-4 rounded-2xl border border-[#E7E5E4] space-y-2">
            <span className="w-6 h-6 rounded-full bg-saffron-600 text-white font-bold text-xs flex items-center justify-center">
              3
            </span>
            <h4 className="font-bold text-sm text-charcoal-950">FAISS Search</h4>
            <p className="text-xs text-charcoal-700">
              Retrieves top-k relevant recipe documents, filtering by strict Jain or Satvik criteria when requested.
            </p>
          </div>

          <div className="bg-[#FAF7F2] p-4 rounded-2xl border border-[#E7E5E4] space-y-2">
            <span className="w-6 h-6 rounded-full bg-saffron-600 text-white font-bold text-xs flex items-center justify-center">
              4
            </span>
            <h4 className="font-bold text-sm text-charcoal-950">Grounded Synthesis</h4>
            <p className="text-xs text-charcoal-700">
              Passes retrieved context to LLM and returns the exact 9-point structured recipe response with interactive cards.
            </p>
          </div>
        </div>
      </div>

      {/* Tech Stack Summary */}
      <div className="bg-[#FAF7F2] rounded-3xl border border-[#E7E5E4] p-8 space-y-6">
        <h2 className="font-serif text-2xl font-bold text-charcoal-950 flex items-center gap-2">
          <Code2 className="w-6 h-6 text-herb-700" />
          <span>Full-Stack Technology Stack</span>
        </h2>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-xs text-charcoal-800">
          <div className="bg-white p-5 rounded-2xl border border-[#E7E5E4] space-y-2">
            <h4 className="font-bold text-sm text-saffron-700">Frontend Technology:</h4>
            <p>• <strong>React 18 + TypeScript</strong> with modern functional hooks</p>
            <p>• <strong>Vite</strong> for ultra-fast compilation and HMR</p>
            <p>• <strong>Tailwind CSS</strong> styled according to the custom Stitch design system</p>
            <p>• <strong>Lucide React</strong> icons and responsive mobile-first layouts</p>
            <p>• <strong>Axios</strong> REST API communication</p>
          </div>

          <div className="bg-white p-5 rounded-2xl border border-[#E7E5E4] space-y-2">
            <h4 className="font-bold text-sm text-herb-700">Backend & AI / ML:</h4>
            <p>• <strong>Python 3.14 / 3.11+ & FastAPI</strong> asynchronous high-performance server</p>
            <p>• <strong>SQLAlchemy 2.0 ORM & SQLite</strong> with seamless migration path to PostgreSQL</p>
            <p>• <strong>FAISS-cpu</strong> for vector similarity search</p>
            <p>• <strong>Sentence-Transformers</strong> dense embeddings</p>
            <p>• <strong>Google GenAI SDK (google.genai)</strong> for configurable Gemini LLM generation</p>
          </div>
        </div>
      </div>

      {/* Developer Portfolio Note */}
      <div className="text-center p-8 bg-white rounded-3xl border border-[#E7E5E4] shadow-warm-sm space-y-3">
        <p className="font-serif text-lg font-bold text-charcoal-950">
          Gujarati Recipe AI Chatbot – Portfolio Submission
        </p>
        <p className="text-xs text-charcoal-700 max-w-xl mx-auto">
          Crafted to demonstrate practical capabilities in full-stack AI engineering, Retrieval-Augmented Generation, vector databases, multilingual NLP, and modern responsive UI design.
        </p>
      </div>
    </div>
  );
};
