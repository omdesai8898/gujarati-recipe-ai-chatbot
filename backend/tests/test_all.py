"""
Comprehensive automated tests for Gujarati Recipe AI Chatbot.
Verifies RAG vector retrieval, language detection, transliteration,
serving scaler, ingredient matcher, favorites, and REST API endpoints.
"""
import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.database.session import SessionLocal, init_db
from backend.services.recipe_service import seed_recipes_if_empty, get_recipe_by_id, scale_recipe
from backend.utils.language import detect_language
from backend.utils.transliteration import is_romanized_gujarati, transliterate_gujlish_to_gujarati
from backend.rag.vector_store import get_vector_store

client = TestClient(app)

@pytest.fixture(scope="session", autouse=True)
def setup_db():
    init_db()
    db = SessionLocal()
    seed_recipes_if_empty(db)
    db.close()

def test_recipes_count():
    """Verify at least 30 authentic recipes exist in database."""
    response = client.get("/api/recipes")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] >= 30
    assert len(data["recipes"]) >= 30

def test_recipe_details():
    """Verify detailed retrieval of Surti Locho."""
    response = client.get("/api/recipes/surti-locho")
    assert response.status_code == 200
    recipe = response.json()
    assert recipe["english_name"] == "Surti Locho"
    assert recipe["gujarati_name"] == "સુરતી લોચો"
    assert len(recipe["ingredients"]) >= 5
    assert len(recipe["instructions"]) >= 3
    assert len(recipe["cooking_tips"]) >= 1

def test_recipe_scaling():
    """Verify dynamic serving size calculation."""
    response = client.post("/api/recipes/scale?recipe_id=surti-locho&target_servings=8")
    assert response.status_code == 200
    data = response.json()
    assert data["target_servings"] == 8
    assert data["original_servings"] == 4
    assert data["multiplier"] == 2.0
    # Original chana dal was 1.0 cup -> should now be 2.0 cups
    chana_dal = next(i for i in data["ingredients"] if "Chana Dal" in i["item"])
    assert chana_dal["scaled_quantity"] == 2.0

def test_ingredient_based_search():
    """Verify pantry matcher with potato, tomato, and besan."""
    payload = {
        "ingredients": ["potato", "tomato", "besan"],
        "is_jain": False
    }
    response = client.post("/api/ingredients/search", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["total_matches"] > 0
    matched_ids = [m["recipe"]["id"] for m in data["matches"]]
    assert any(x in matched_ids for x in ["batata-poha", "sev-tameta", "khaman-dhokla", "surti-locho"])

def test_language_detection():
    """Verify script detection across Gujarati, Hindi, and English."""
    assert detect_language("સુરતી લોચો કેમ બનાવવો?") == "gu"
    assert detect_language("ढोकला कैसे बनाते हैं?") == "hi"
    assert detect_language("How to make Khaman Dhokla?") == "en"

def test_transliteration_detection():
    """Verify Romanized Gujarati (Gujlish) detection and mapping."""
    query = "Locho kem banavvo?"
    assert is_romanized_gujarati(query) is True
    is_trans, gu_text = transliterate_gujlish_to_gujarati(query)
    assert is_trans is True
    assert "લોચો" in gu_text
    assert "કેમ" in gu_text
    assert "બનાવવો" in gu_text

def test_faiss_rag_retrieval_accuracy():
    """Verify FAISS vector retrieval matches relevant dishes."""
    vs = get_vector_store()
    results = vs.search("winter special vegetable clay pot undhiyu with papdi and muthia", top_k=3)
    assert len(results) > 0
    top_recipe, score = results[0]
    assert top_recipe["id"] == "gujarati-undhiyu"
    assert score > 0.4

def test_chat_english_query():
    """Verify chat endpoint with English query."""
    payload = {
        "message": "How do I make Surti Locho at home?",
        "session_id": "test-session-en",
        "language": "en"
    }
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "Surti Locho" in data["message"]
    assert "Ingredients" in data["message"]
    assert len(data["recipe_cards"]) > 0

def test_chat_gujarati_query():
    """Verify chat endpoint handles native Gujarati and transliteration."""
    payload = {
        "message": "લોચો કેમ બનાવવો?",
        "session_id": "test-session-gu",
        "language": "gu"
    }
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["detected_language"] == "gu"
    assert len(data["recipe_cards"]) > 0

def test_chat_unsupported_query_politeness():
    """Verify assistant politely deflects non-cooking queries."""
    payload = {
        "message": "What is the capital of France and how to write Python code?",
        "session_id": "test-session-polite",
        "language": "en"
    }
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "Gujarati" in data["message"]

def test_favorites_crud():
    """Verify adding, listing, and removing favorite recipes."""
    # Add favorite
    add_res = client.post("/api/favorites", json={"recipe_id": "handvo", "session_id": "test-user-1"})
    assert add_res.status_code == 200

    # Get favorites
    get_res = client.get("/api/favorites?session_id=test-user-1")
    assert get_res.status_code == 200
    favs = get_res.json()
    assert any(r["id"] == "handvo" for r in favs)

    # Delete favorite
    del_res = client.delete("/api/favorites/handvo?session_id=test-user-1")
    assert del_res.status_code == 200

    # Confirm removal
    get_res2 = client.get("/api/favorites?session_id=test-user-1")
    favs2 = get_res2.json()
    assert not any(r["id"] == "handvo" for r in favs2)
