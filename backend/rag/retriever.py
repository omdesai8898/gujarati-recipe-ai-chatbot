"""
RAG Orchestration and Multilingual LLM Integration.
Executes the full RAG workflow with FAISS retrieval and configurable LLM provider.
"""
import os
import json
from typing import Dict, Any, List, Optional
from backend.rag.vector_store import get_vector_store
from backend.rag.prompt_templates import SYSTEM_PROMPT, build_rag_user_prompt
from backend.utils.language import detect_language
from backend.utils.transliteration import is_romanized_gujarati, transliterate_gujlish_to_gujarati

class RAGPipeline:
    def __init__(self):
        self.vector_store = get_vector_store()
        self.api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        self.llm_client = None

        if self.api_key:
            try:
                from google import genai
                self.llm_client = genai.Client(api_key=self.api_key)
                print(f"[RAGPipeline] Initialized Google GenAI Client with model {self.model_name}")
            except Exception as e:
                print(f"[RAGPipeline] Warning: Could not initialize google.genai: {e}")

    def format_recipe_for_context(self, recipe: Dict[str, Any]) -> str:
        """Formats a recipe JSON dictionary into clear textual context for LLM."""
        ings = ", ".join(f"{i['quantity']} {i['unit']} {i['item']}" for i in recipe.get("ingredients", []))
        steps = " | ".join(f"Step {idx+1}: {s}" for idx, s in enumerate(recipe.get("instructions", [])))
        tips = "; ".join(recipe.get("cooking_tips", []))
        dietary = recipe.get("dietary", {})
        diet_str = f"Veg: {dietary.get('is_vegetarian')}, Jain: {dietary.get('is_jain_friendly')}, No-Onion-Garlic: {not dietary.get('has_onion_garlic')}"

        return (
            f"Recipe ID: {recipe.get('id')}\n"
            f"Names: {recipe.get('english_name')} / {recipe.get('gujarati_name')} / {recipe.get('hindi_name')}\n"
            f"Category: {recipe.get('category')}, Style: {recipe.get('regional_style')}, Difficulty: {recipe.get('difficulty')}\n"
            f"Times: Prep {recipe.get('prep_time_minutes')}m, Cook {recipe.get('cook_time_minutes')}m, Servings {recipe.get('serving_size')}\n"
            f"Dietary Suitability: {diet_str}\n"
            f"Description: {recipe.get('description')}\n"
            f"Ingredients: {ings}\n"
            f"Instructions: {steps}\n"
            f"Cooking Tips: {tips}\n"
            f"Variations: {', '.join(recipe.get('variations', []))}\n"
        )

    def generate_grounded_fallback_response(
        self,
        query: str,
        retrieved_recipes: List[Dict[str, Any]],
        lang: str,
        is_transliterated: bool,
        transliterated_gu: Optional[str]
    ) -> str:
        """
        Grounded response generator when external LLM API key is not yet set in environment.
        Strictly follows the required 9-point structured output using the authentic RAG data.
        """
        if not retrieved_recipes:
            if lang == "gu":
                return (
                    "માફ કરશો, આ પ્રશ્ન માટે અમારી ગુજરાતી વાનગી સૂચિમાં કોઈ માહિતી મળી નથી. "
                    "હું ગુજરાતી રસોઈ સ્પેશિયાલિસ્ટ છું. તમે ઢોકળા, ઊંધિયું, લોચો, ખમણ, કે થેપલા વિશે પૂછી શકો છો!"
                )
            elif lang == "hi":
                return (
                    "क्षमा करें, इस सवाल के लिए हमारे गुजराती रेसिपी डेटाबेस में कोई मेल नहीं मिला। "
                    "मैं एक विशेष गुजराती कुकिंग असिस्टेंट हूँ। आप लोचो, उंधियू, ढोकला, या खांडवी के बारे में पूछ सकते हैं!"
                )
            else:
                return (
                    "I specialize in authentic Gujarati cooking! I couldn't find a direct match for this in our database. "
                    "Please ask about classic dishes like Surti Locho, Gujarati Undhiyu, Khaman, Handvo, or Dal Dhokli."
                )

        primary = retrieved_recipes[0]
        servings = primary.get("serving_size", 4)
        prep = primary.get("prep_time_minutes", 15)
        cook = primary.get("cook_time_minutes", 20)

        ing_lines = []
        for ing in primary.get("ingredients", []):
            jain_note = f" (Jain option: {ing['jain_substitute']})" if ing.get("jain_substitute") else ""
            ing_lines.append(f"• {ing['quantity']} {ing['unit']} {ing['item']}{jain_note}")

        step_lines = [f"{idx+1}. {step}" for idx, step in enumerate(primary.get("instructions", []))]
        tip_lines = [f"• {tip}" for tip in primary.get("cooking_tips", [])]
        variation_lines = [f"• {v}" for v in primary.get("variations", [])]

        if lang == "gu":
            name_display = f"{primary.get('gujarati_name')} ({primary.get('english_name')})"
            header_notice = (
                "> [!NOTE]\n"
                "> **સૂચના**: લાઇવ LLM જનરેશન માટે `.env` ફાઇલમાં `GEMINI_API_KEY` સેટ કરો. "
                "નીચેની માહિતી અધિકૃત RAG ડેટાબેઝમાંથી સીધી લેવામાં આવી છે.\n\n"
                if not self.api_key else ""
            )
            return (
                f"{header_notice}"
                f"### 1. વાનગીનું નામ: {name_display}\n\n"
                f"### 2. પરિચય:\n{primary.get('description')}\n\n"
                f"### 3. તૈયારીનો સમય: {prep} મિનિટ\n"
                f"### 4. રાંધવાનો સમય: {cook} મિનિટ\n"
                f"### 5. સર્વિંગ સાઈઝ: {servings} વ્યક્તિઓ માટે\n\n"
                f"### 6. સામગ્રી અને પ્રમાણ:\n" + "\n".join(ing_lines) + "\n\n"
                f"### 7. બનાવવાની સ્ટેપ-બાય-સ્ટેપ રીત:\n" + "\n".join(step_lines) + "\n\n"
                f"### 8. રસોઈની સિક્રેટ ટિપ્સ:\n" + "\n".join(tip_lines) + "\n\n"
                f"### 9. વૈકલ્પિક વિવિધતાઓ:\n" + ("\n".join(variation_lines) if variation_lines else "• પરંપરાગત રીત")
            )
        elif lang == "hi":
            name_display = f"{primary.get('hindi_name')} ({primary.get('english_name')})"
            header_notice = (
                "> [!NOTE]\n"
                "> **सूचना**: लाइव LLM जनरेशन के लिए `.env` में `GEMINI_API_KEY` कॉन्फ़िगर करें। "
                "नीचे दी गई जानकारी RAG नॉलेज बेस से प्रस्तुत है।\n\n"
                if not self.api_key else ""
            )
            return (
                f"{header_notice}"
                f"### 1. रेसिपी का नाम: {name_display}\n\n"
                f"### 2. विवरण:\n{primary.get('description')}\n\n"
                f"### 3. तैयारी का समय: {prep} मिनट\n"
                f"### 4. पकाने का समय: {cook} मिनट\n"
                f"### 5. सर्विंग साइज: {servings} लोगों के लिए\n\n"
                f"### 6. सामग्री और माप:\n" + "\n".join(ing_lines) + "\n\n"
                f"### 7. बनाने की विधि (Step-by-Step):\n" + "\n".join(step_lines) + "\n\n"
                f"### 8. कुकिंग टिप्स:\n" + "\n".join(tip_lines) + "\n\n"
                f"### 9. वैकल्पिक विविधताएं:\n" + ("\n".join(variation_lines) if variation_lines else "• पारंपरिक विधि")
            )
        else:
            name_display = f"{primary.get('english_name')} ({primary.get('gujarati_name')})"
            header_notice = (
                "> [!NOTE]\n"
                "> **Configuration Note**: To enable live Gemini LLM generation, set `GEMINI_API_KEY` in your `.env` file. "
                "The authentic recipe response below is retrieved directly from our FAISS RAG vector store.\n\n"
                if not self.api_key else ""
            )
            return (
                f"{header_notice}"
                f"### 1. Recipe Name: {name_display}\n\n"
                f"### 2. Short Description:\n{primary.get('description')}\n\n"
                f"### 3. Preparation Time: {prep} minutes\n"
                f"### 4. Cooking Time: {cook} minutes\n"
                f"### 5. Serving Size: {servings} servings\n\n"
                f"### 6. Ingredients with Quantities:\n" + "\n".join(ing_lines) + "\n\n"
                f"### 7. Step-by-Step Instructions:\n" + "\n".join(step_lines) + "\n\n"
                f"### 8. Cooking Tips:\n" + "\n".join(tip_lines) + "\n\n"
                f"### 9. Optional Variations:\n" + ("\n".join(variation_lines) if variation_lines else "• Classic heritage style")
            )

    def answer_query(
        self,
        query: str,
        session_id: str,
        requested_language: str = "auto",
        dietary_preference: Optional[str] = None,
        chat_history: str = ""
    ) -> Dict[str, Any]:
        """
        Full RAG pipeline execution:
        1. Query normalization & transliteration detection
        2. Vector retrieval via FAISS
        3. Context formulation
        4. LLM synthesis or grounded response
        """
        # Step 1: Normalization and Language Detection
        is_transliterated = False
        transliterated_gu = None

        if is_romanized_gujarati(query):
            is_transliterated, transliterated_gu = transliterate_gujlish_to_gujarati(query)

        detected_lang = detect_language(query)
        effective_lang = requested_language if requested_language in ["gu", "hi", "en"] else detected_lang
        if requested_language == "auto" and is_transliterated:
            effective_lang = "gu"

        # Step 2: Vector Search in FAISS
        search_query = f"{query} {transliterated_gu if transliterated_gu else ''}"
        is_jain = (dietary_preference == "jain")
        search_results = self.vector_store.search(search_query, top_k=3, is_jain=is_jain)

        retrieved_recipes = [rec for rec, score in search_results]
        recipe_cards = [
            {
                "id": r["id"],
                "english_name": r["english_name"],
                "gujarati_name": r["gujarati_name"],
                "hindi_name": r["hindi_name"],
                "category": r["category"],
                "difficulty": r["difficulty"],
                "prep_time_minutes": r["prep_time_minutes"],
                "cook_time_minutes": r["cook_time_minutes"],
                "serving_size": r["serving_size"],
                "image_url": r.get("image_url")
            }
            for r in retrieved_recipes
        ]

        # Step 3: Check for unrelated / non-cooking queries
        cooking_keywords = [
            "cook", "recipe", "make", "prepare", "ingredient", "serving", "food", "dish", "locho",
            "khaman", "undhiyu", "thepla", "khakhra", "dhokli", "kadhi", "khichdi", "olo", "muthiya",
            "kachori", "khandvi", "dabeli", "puran", "poli", "shrikhand", "basundi", "mohanthal",
            "sukhdi", "khichu", "sev", "tameta", "poha", "rotli", "jain", "breakfast", "dinner",
            "lunch", "snack", "farsan", "sweet", "mithai", "shaak", "banavvo", "banavvi", "rasoi",
            "kem", "kevi", "rite", "su", "chhe", "batao", "kaise", "banae", "kya", "swad"
        ]
        is_cooking_related = any(k in query.lower() for k in cooking_keywords) or bool(is_transliterated) or (detected_lang in ["gu", "hi"])

        if not is_cooking_related and not retrieved_recipes:
            if effective_lang == "gu":
                polite_reply = (
                    "નમસ્તે! હું 'રસોઈ મિત્ર' છું — તમારો અંગત ગુજરાતી રસોઈ સહાયક. "
                    "હું માત્ર અધિકૃત ગુજરાતી વાનગીઓ, શાક, ફરસાણ અને મીઠાઈ બનાવવામાં મદદ કરી શકું છું. "
                    "તમે મને સુરતી લોચો, ઊંધિયું, ખમણ ઢોકળા કે મેથીના થેપલા વિશે પૂછી શકો છો!"
                )
            elif effective_lang == "hi":
                polite_reply = (
                    "नमस्ते! मैं 'रसोई मित्र' हूँ — आपका गुजराती कुकिंग असिस्टेंट। "
                    "मैं केवल प्रामाणिक गुजराती शाकाहारी व्यंजनों, फरसाण और मिठाइयों में विशेषज्ञता रखता हूँ। "
                    "कृपया मुझसे सूरती लोचो, उंधियू, खांडवी या दाल ढोकली के बारे में पूछें!"
                )
            else:
                polite_reply = (
                    "Hello! I am 'Rasoi Mitra', your specialized Gujarati Cooking Assistant. "
                    "I focus exclusively on authentic Gujarati culinary arts, farsan, shaak, and heritage sweets. "
                    "Please ask me about recipes like Surti Locho, Gujarati Undhiyu, Khandvi, Handvo, or Dal Dhokli!"
                )

            return {
                "session_id": session_id,
                "message": polite_reply,
                "detected_language": effective_lang,
                "is_transliterated": is_transliterated,
                "transliterated_gujarati": transliterated_gu,
                "recipe_cards": [],
                "suggestions": ["How to make Surti Locho?", "Explain Gujarati Undhiyu recipe", "Suggest a quick breakfast"]
            }

        # Step 4: LLM Generation (if client available) or Grounded Synthesis
        context_str = "\n---\n".join(self.format_recipe_for_context(r) for r in retrieved_recipes)

        if self.llm_client:
            try:
                user_prompt = build_rag_user_prompt(
                    user_query=query,
                    retrieved_recipes_context=context_str,
                    target_language=effective_lang,
                    chat_history=chat_history,
                    transliterated_text=transliterated_gu or ""
                )

                response = self.llm_client.models.generate_content(
                    model=self.model_name,
                    contents=user_prompt,
                    config={"system_instruction": SYSTEM_PROMPT, "temperature": 0.2}
                )
                generated_text = response.text
            except Exception as e:
                print(f"[RAGPipeline] LLM API call error: {e}. Falling back to structured grounding.")
                generated_text = self.generate_grounded_fallback_response(
                    query, retrieved_recipes, effective_lang, is_transliterated, transliterated_gu
                )
        else:
            generated_text = self.generate_grounded_fallback_response(
                query, retrieved_recipes, effective_lang, is_transliterated, transliterated_gu
            )

        # Smart follow-up suggestions
        suggestions = [
            f"Convert this recipe to 6 servings",
            "What is the Jain version of this dish?",
            "What side dish or chutney pairs best with this?"
        ]
        if retrieved_recipes:
            suggestions.insert(0, f"Chef tips for making {retrieved_recipes[0]['english_name']}")

        return {
            "session_id": session_id,
            "message": generated_text,
            "detected_language": effective_lang,
            "is_transliterated": is_transliterated,
            "transliterated_gujarati": transliterated_gu,
            "recipe_cards": recipe_cards,
            "suggestions": suggestions[:3]
        }

_rag_pipeline_instance = None

def get_rag_pipeline() -> RAGPipeline:
    global _rag_pipeline_instance
    if _rag_pipeline_instance is None:
        _rag_pipeline_instance = RAGPipeline()
    return _rag_pipeline_instance
