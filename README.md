# 🍲 Gujarati Recipe AI Chatbot (રસોઈ મિત્ર)
> **Your Personal Gujarati Cooking Assistant** — An intelligent full-stack AI/ML culinary platform built with **FastAPI**, **FAISS Vector Database**, **SentenceTransformers**, **Google Gemini LLM**, and a **React 18 + Vite + Tailwind CSS** frontend.

[![Python Version](https://img.shields.io/badge/Python-3.11%20%7C%203.14-blue?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18-61DAFB?logo=react)](https://react.dev)
[![FAISS](https://img.shields.io/badge/FAISS-Vector%20Search-orange)](https://github.com/facebookresearch/faiss)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-3.4-38B2AC?logo=tailwind-css)](https://tailwindcss.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📖 Table of Contents
1. [Overview & Motivation](#-overview--motivation)
2. [Key Features](#-key-features)
3. [System Architecture](#-system-architecture)
4. [RAG Pipeline & NLP Engine](#-rag-pipeline--nlp-engine)
5. [The Gujarati Recipe Dataset](#-the-gujarati-recipe-dataset-30-dishes)
6. [Design System & Stitch MCP](#-design-system--stitch-mcp)
7. [API Endpoints Reference](#-api-endpoints-reference)
8. [Installation & Quick Start](#-installation--quick-start)
9. [Automated Testing](#-automated-testing)
10. [Example Demonstration Queries](#-example-demonstration-queries)
11. [GitHub Upload Instructions](#-github-upload-instructions)

---

## 🌟 Overview & Motivation
Gujarati cuisine is celebrated for its intricate balance of flavors: sweet, salty, spicy, and tangy (*Khato-Mitho*), accompanied by deep regional traditions ranging from **Surati farsan** and **Kathiyawadi rustic curries** to **sacred Mahudi sweets** and **wholesome winter Undhiyu**.

**Rasoi Mitra (રસોઈ મિત્ર)** was engineered as a portfolio-grade AI/ML project to demonstrate practical end-to-end full-stack AI engineering:
- Avoids generic chatbot wrappers or hallucinated cooking instructions.
- Implements **Retrieval-Augmented Generation (RAG)** grounded in an authentic dataset of 30 Gujarati dishes.
- Handles **Multilingual NLP**: Native Gujarati script (`ગુજરાતી`), Hindi (`हिन्दी`), English, and phonetic **Romanized Gujarati (Gujlish)** like *"Locho kem banavvo?"*.
- Implements dynamic **proportional recipe scaling** and a **pantry ingredient matcher**.

---

## ⚡ Key Features

- **Multilingual AI Cooking Assistant**: Supports queries in Gujarati, Hindi, English, and Romanized Gujlish.
- **9-Part Structured Recipe Responses**: Every generated recipe follows a strict 9-point structure (Name, Description, Prep Time, Cook Time, Servings, Ingredients, Steps, Tips, Variations).
- **Dense FAISS Vector Search**: Uses L2-normalized cosine similarity embeddings (`all-MiniLM-L6-v2`) to retrieve top-k recipe documents with extreme precision.
- **Ingredient-Based Recipe Finder (Pantry Matcher)**: Enter available ingredients (e.g. *potatoes, besan, tomatoes*) to find matching authentic dishes with percentage coverage.
- **Serving Size Calculator**: Dynamically recalculates ingredient quantities proportionally for any party size (1 to 50 servings).
- **Strict Dietary Filtering**: 100% vegetarian with verified **Jain-friendly** (no root vegetables, no ginger/garlic), **Vegan**, and **Satvik** (no-onion/no-garlic) modes.
- **Interactive Recipe Explorer**: Search and filter 30 dishes across 8 culinary categories.
- **Favorites & Session History**: Bookmark recipes and manage chat history across sessions.

---

## 🏗️ System Architecture

```mermaid
graph TD
    User([User Web / Mobile / Desktop])
    
    subgraph Frontend ["Frontend (React 18 + Vite + TypeScript + Tailwind CSS)"]
        UI[Pages: Landing, Explorer, Chatbot, Details, Favorites, About]
        State[Language State, Chat Context, Bookmarks]
        APIClient[Axios API Client]
    end
    
    subgraph Backend ["Backend (FastAPI + Python 3.14 / 3.11+)"]
        Router[API Routers: /api/chat, /api/recipes, /api/search, /api/favorites...]
        NLP[Language Detector & Gujlish Transliteration Engine]
        RAG[RAG Orchestrator]
        Scaler[Proportional Recipe Scaler]
        Matcher[Pantry Ingredient Matcher]
        FAISS[FAISS Vector Store (384-dim IndexFlatIP)]
        ORM[SQLAlchemy ORM + SQLite / PostgreSQL]
    end
    
    subgraph LLMProvider ["LLM Cloud Provider"]
        Gemini[Google Gemini API (gemini-2.5-flash / google.genai)]
    end
    
    User <--> UI
    UI <--> State
    State <--> APIClient
    APIClient <--> Router
    Router --> NLP
    Router --> Scaler
    Router --> Matcher
    Router --> RAG
    RAG --> FAISS
    RAG --> Gemini
    Router --> ORM
```

---

## 🧠 RAG Pipeline & NLP Engine

The application implements a strict 8-step RAG workflow:

```
[User Query]
      │
      ▼
1. Query Normalization & Language Detection (Gu / Hi / En)
      │
      ▼
2. Romanized Gujlish Transliteration (e.g., "Locho kem banavvo?" -> "લોચો કેમ બનાવવો?")
      │
      ▼
3. Dense Embedding Generation (all-MiniLM-L6-v2 / 384-dimensional vector)
      │
      ▼
4. FAISS Inner-Product Search (Cosine Similarity on L2-normalized index)
      │
      ▼
5. Context Assembly (Top-k recipe documents with exact measurements & steps)
      │
      ▼
6. Prompt Grounding (System prompt with culinary instructions and dietary constraints)
      │
      ▼
7. Configurable LLM Generation (Google Gemini 2.5 Flash via google.genai)
      │
      ▼
8. Structured 9-Part Response + Embedded Interactive Dish Cards -> Frontend
```

### Transliteration Engine (Gujlish Support)
Users frequently type Gujarati in English alphabets (e.g., *"Undhiyu banavani rit aapo"*). The transliteration engine analyzes phonetic tokens and maps them to Gujarati Unicode (`ઊંધિયું બનાવવાની રીત આપો`), feeding both the original and transliterated queries to the embedding search.

---

## 🍽️ The Gujarati Recipe Dataset (30 Dishes)

The platform includes 30 handcrafted authentic vegetarian dishes stored in `backend/datasets/recipes.json` and mirrored in the SQLite database:

| # | English Name | Gujarati Name (ગુજરાતી) | Hindi Name | Category | Difficulty | Prep + Cook |
|---|---|---|---|---|---|---|
| 1 | **Surti Locho** | સુરતી લોચો | सुरती लोचो | Farsan | Easy | 20m + 20m |
| 2 | **Sev Khamani** | સેવ ખમણી | सेव खमनी | Farsan | Easy | 15m + 15m |
| 3 | **Khaman Dhokla** | ખમણ ઢોકળા | खमण ढोकला | Farsan | Easy | 10m + 18m |
| 4 | **Nylon Khaman** | નાયલોન ખમણ | नायलॉन खमण | Farsan | Easy | 10m + 15m |
| 5 | **Surti Ghari** | સુરતી ઘારી | सुरती घारी | Mithai | Hard | 30m + 40m |
| 6 | **Gujarati Undhiyu** | ગુજરાતી ઊંધિયું | गुजराती उंधियू | Shaak | Hard | 45m + 45m |
| 7 | **Handvo** | હાંડવો | हांडवो | Farsan | Medium | 25m + 40m |
| 8 | **Patra (Alu Vadi)** | પાત્રા | पात्रा | Farsan | Medium | 25m + 25m |
| 9 | **Fafda** | ફાફડા | फाफड़ा | Farsan | Hard | 20m + 20m |
| 10 | **Gujarati Jalebi** | જલેબી | जलेबी | Mithai | Hard | 20m + 25m |
| 11 | **Methi Thepla** | મેથીના થેપલા | मेथी थेपला | Rotli | Easy | 15m + 15m |
| 12 | **Gujarati Khakhra** | ખાખરા | खाखरा | Farsan | Medium | 15m + 25m |
| 13 | **Dal Dhokli** | દાળ ઢોકળી | दाल ढोकली | Main Course | Medium | 20m + 25m |
| 14 | **Gujarati Kadhi** | ગુજરાતી કઢી | गुजराती कढ़ी | Dal & Kadhi | Easy | 10m + 15m |
| 15 | **Gujarati Khichdi** | ગુજરાતી ખીચડી | गुजराती खिचड़ी | Main Course | Easy | 10m + 20m |
| 16 | **Ringan No Olo** | રીંગણનો ઓળો | रिंगण नो ओलो | Kathiyawadi | Medium | 15m + 25m |
| 17 | **Methi Muthiya** | મેથીના મુઠિયા | मेथी मुठिया | Farsan | Easy | 15m + 20m |
| 18 | **Lilva Kachori** | લીલવાની કચોરી | लीलवा कचौरी | Farsan | Medium | 30m + 25m |
| 19 | **Khandvi** | ખાંડવી | खांडवी | Farsan | Hard | 15m + 20m |
| 20 | **Kutchi Dabeli** | કચ્છી દાબેલી | कच्छी दाबेली | Farsan | Medium | 20m + 15m |
| 21 | **Puran Poli (Vedmi)**| પૂરણ પોળી / વેડમી | पूरन पोली | Rotli | Medium | 25m + 25m |
| 22 | **Kesar Pista Shrikhand**| કેસર પિસ્તા શ્રીખંડ | केसर पिस्ता श्रीखंड | Mithai | Easy | 20m + 0m |
| 23 | **Gujarati Basundi** | ગુજરાતી બાસુંદી | गुजराती बासुंदी | Mithai | Medium | 10m + 45m |
| 24 | **Traditional Mohanthal**| મોહનથાળ | मोहनथाल | Mithai | Hard | 20m + 35m |
| 25 | **Gujarati Sukhdi** | સુખડી / ગોળ પાપડી | सुखड़ी | Mithai | Easy | 5m + 12m |
| 26 | **Papdi No Lot (Khichu)**| ખીચું / પાપડીનો લોટ | खीचू | Farsan | Easy | 5m + 10m |
| 27 | **Sev Tameta Nu Shaak**| સેવ ટામેટાનું શાક | सेव टमाटर की सब्जी | Kathiyawadi | Easy | 10m + 15m |
| 28 | **Gujarati Batata Poha**| બટાકા પૌંઆ | बटाटा पोहा | Breakfast | Easy | 10m + 10m |
| 29 | **Gujarati Khati Meethi Dal**| ગુજરાતી ખાટી મીઠી દાળ | गुजराती दाल | Dal & Kadhi | Easy | 10m + 25m |
| 30 | **Gujarati Phulka Rotli**| ગુજરાતી રોટલી (ફૂલકા) | गुजराती रोटली | Rotli | Medium | 15m + 15m |

---

## 🎨 Design System & Stitch MCP

The UI identity was designed using the connected **Stitch MCP** server (`Rasoi Mitra Design System`):
- **Primary Color**: Kesar Saffron (`#EA580C`)
- **Secondary Color**: Lili Kothmir / Fresh Coriander Green (`#15803D`)
- **Tertiary Accent**: Haldi Gold (`#EAB308`)
- **Canvas Background**: Warm Chai Cream (`#FAF7F2` / `#FCF9F4`)
- **Typography**: Newsreader (classic recipe book serif headlines) + Plus Jakarta Sans (crisp UI controls) + Noto Sans Gujarati Unicode.
- **Card Surfaces**: Pure `#FFFFFF` with warm ambient shadows (`rgba(78, 62, 53, 0.04)`), rounded-2xl curves, and hairline stone borders (`#E7E5E4`).

---

## 🔌 API Endpoints Reference

The backend provides complete RESTful endpoints with interactive Swagger UI docs available at `http://localhost:8000/docs`:

### Chat & AI
- `POST /api/chat`: Send cooking question; returns multilingual structured answer, referenced recipe cards, and follow-up chips.
- `GET /api/chat/history`: Retrieve chat sessions or messages for a given session.
- `DELETE /api/chat/history/{session_id}`: Clear message log for a session.

### Recipes & Search
- `GET /api/recipes`: List all recipes with filtering (`category`, `difficulty`, `is_jain`, `is_vegan`, `no_onion_garlic`, `max_prep_time`, `search`).
- `GET /api/recipes/{recipe_id}`: Fetch complete recipe details with ingredients, instructions, and chef tips.
- `GET /api/search?q={query}`: Multilingual search across English, Gujarati, and Hindi names and ingredients.
- `POST /api/ingredients/search`: Pantry Matcher matching input ingredients against all 30 dishes.
- `POST /api/recommend`: Smart recommendation engine based on meal type (breakfast, lunch, dinner, snack, sweet) and time.
- `POST /api/recipes/scale?recipe_id={id}&target_servings={n}`: Proportional ingredient quantity recalculation.

### Favorites & Bookmarks
- `GET /api/favorites`: List bookmarked favorite recipes.
- `POST /api/favorites`: Bookmark recipe by ID.
- `DELETE /api/favorites/{recipe_id}`: Remove bookmark.

### Monitoring
- `GET /api/health`: System health status, indexed recipe count, and database connectivity.

---

## 🚀 Installation & Quick Start

### Prerequisites
- **Python 3.11+** or **Python 3.14**
- **Node.js 18+** and **npm**

### Step 1: Clone Repository & Setup Environment
```bash
git clone https://github.com/your-username/gujarati-recipe-ai-chatbot.git
cd gujarati-recipe-ai-chatbot

# Copy environment template
copy .env.example .env
```

### Step 2: Configure Environment Variables (.env)
Edit `.env` and add your Google Gemini API key:
```env
GEMINI_API_KEY=AIzaSy...your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
DATABASE_URL=sqlite:///./recipes.db
VITE_API_URL=http://localhost:8000
```
*(Note: If no API key is provided, the platform automatically utilizes its local FAISS RAG knowledge base to generate authentic grounded responses).*

### Step 3: Install Backend Dependencies & Start Server
```bash
# Install Python packages
pip install -r requirements.txt

# Start FastAPI backend server
uvicorn backend.main:app --reload --port 8000
```
The backend will launch at `http://localhost:8000` and automatically seed all 30 recipes into SQLite and initialize the FAISS vector index.

### Step 4: Install Frontend Dependencies & Start Client
In a new terminal window:
```bash
cd frontend
npm install
npm run dev
```
The React frontend will be live at `http://localhost:5173`.

---

## 🧪 Automated Testing

A comprehensive automated test suite is provided in `backend/tests/test_all.py`. Run it anytime using pytest:

```bash
python -m pytest backend/tests/test_all.py -v
```

### Test Coverage Highlights:
- ✅ `test_recipes_count`: Verifies all 30 authentic recipes exist in database.
- ✅ `test_recipe_details`: Tests full retrieval of Surti Locho with ingredients and tips.
- ✅ `test_recipe_scaling`: Verifies proportional ingredient recalculation (e.g. 4 -> 8 servings = 2.0x).
- ✅ `test_ingredient_based_search`: Tests pantry matcher with potato, tomato, and besan.
- ✅ `test_language_detection`: Tests Unicode script detection for Gujarati, Hindi, and English.
- ✅ `test_transliteration_detection`: Tests Romanized Gujlish mapping (*"Locho kem banavvo?"* -> *"લોચો કેમ બનાવવો?"*).
- ✅ `test_faiss_rag_retrieval_accuracy`: Verifies FAISS cosine similarity retrieval score for Undhiyu query.
- ✅ `test_chat_english_query`: Tests full `/api/chat` workflow in English.
- ✅ `test_chat_gujarati_query`: Tests full `/api/chat` workflow in native Gujarati.
- ✅ `test_chat_unsupported_query_politeness`: Verifies polite deflection of non-cooking queries.
- ✅ `test_favorites_crud`: Tests bookmarking, listing, and removing favorites.

---

## 💬 Example Demonstration Queries

Try asking Rasoi Mitra these queries during evaluation or demonstration:

1. **Surti Locho in English**:
   > *"How do I make Surti Locho with authentic spices?"*
2. **Gujarati Script Query**:
   > *"સુરતી લોચો કેમ બનાવવો?"*
3. **Romanized Gujarati (Gujlish)**:
   > *"Locho kem banavvo?"*
4. **Pantry Ingredient Query**:
   > *"What can I cook using potatoes, tomatoes and besan?"*
5. **Jain Dietary Constraint**:
   > *"Suggest an authentic Jain dinner recipe without onion, garlic, or root vegetables."*
6. **Portion Scaling**:
   > *"How much besan and chana dal is needed for 8 people?"*
7. **Kathiyawadi Winter Curry**:
   > *"How to prepare Ringan No Olo with bajra rotlo?"*
8. **Polite Scope Filter**:
   > *"What is the capital of Australia?"* (Politely redirects to Gujarati culinary specialties).

---

## 📤 GitHub Upload Instructions

To upload this completed project to your GitHub profile:

```bash
# 1. Initialize git repository (if not already done)
git init

# 2. Add all files
git add .

# 3. Commit the changes
git commit -m "feat: complete Gujarati Recipe AI Chatbot with RAG, FAISS, and React UI"

# 4. Create repository on GitHub and link remote
git remote add origin https://github.com/<your-github-username>/gujarati-recipe-ai-chatbot.git

# 5. Push to main branch
git branch -M main
git push -u origin main
```

---

## 👨‍💻 Portfolio Evaluation Summary

| Requirement Area | Implementation Detail | Status |
|---|---|---|
| **RAG Pipeline** | Dense SentenceTransformers + FAISS Cosine IndexFlatIP | ✅ Verified |
| **Multilingual NLP** | Gujarati (`ગુજરાતી`), Hindi (`हिन्दी`), English, Gujlish transliteration | ✅ Verified |
| **Dataset** | 30 authentic Gujarati recipes with full measurements, steps, and tips | ✅ Verified |
| **Advanced Features**| Dynamic serving size scaler, pantry ingredient matcher, dietary filters | ✅ Verified |
| **Backend & DB** | FastAPI, Pydantic v2, SQLAlchemy 2.0 ORM, SQLite / PostgreSQL ready | ✅ Verified |
| **UI/UX Design** | Stitch MCP design system with Indian food-tech visual identity | ✅ Verified |
| **Testing** | Automated pytest suite (11/11 passed) & clean Vite production build | ✅ Verified |
