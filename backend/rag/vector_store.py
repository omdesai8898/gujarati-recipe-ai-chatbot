"""
FAISS Vector Store for Gujarati Recipes.
Stores recipe document embeddings and performs cosine similarity retrieval.
"""
import os
import json
import faiss
import numpy as np
from typing import List, Dict, Any, Tuple, Optional
from backend.embeddings.embedder import compute_embeddings

class RecipeVectorStore:
    def __init__(self, recipes_path: Optional[str] = None):
        if recipes_path is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            recipes_path = os.path.join(base_dir, "datasets", "recipes.json")

        self.recipes_path = recipes_path
        self.recipes: List[Dict[str, Any]] = []
        self.recipe_map: Dict[str, Dict[str, Any]] = {}
        self.doc_texts: List[str] = []
        self.recipe_ids: List[str] = []
        self.dimension: int = 384
        self.index: Optional[faiss.IndexFlatIP] = None

        self.load_and_index()

    def _prepare_document_text(self, recipe: Dict[str, Any]) -> str:
        ingredients_list = ", ".join(
            f"{ing.get('quantity', '')} {ing.get('unit', '')} {ing.get('item', '')}"
            for ing in recipe.get("ingredients", [])
        )
        instructions_text = " ".join(recipe.get("instructions", []))
        tips_text = " ".join(recipe.get("cooking_tips", []))
        variations_text = " ".join(recipe.get("variations", []))
        dietary = recipe.get("dietary", {})
        dietary_tags = []
        if dietary.get("is_jain_friendly"):
            dietary_tags.append("Jain friendly no root vegetables")
        if dietary.get("is_vegan"):
            dietary_tags.append("Vegan dairy free")
        if not dietary.get("has_onion_garlic"):
            dietary_tags.append("No onion no garlic pure satvik")

        doc = (
            f"Recipe: {recipe.get('english_name')} | Gujarati: {recipe.get('gujarati_name')} | Hindi: {recipe.get('hindi_name')}. "
            f"Category: {recipe.get('category')} | Style: {recipe.get('regional_style')}. "
            f"Dietary: {', '.join(dietary_tags)}. "
            f"Description: {recipe.get('description')} "
            f"Ingredients: {ingredients_list}. "
            f"Cooking Steps: {instructions_text} "
            f"Chef Tips: {tips_text} "
            f"Variations: {variations_text}"
        )
        return doc

    def load_and_index(self):
        """Loads recipes from JSON and builds the FAISS cosine index."""
        if not os.path.exists(self.recipes_path):
            raise FileNotFoundError(f"Recipes file not found at: {self.recipes_path}")

        with open(self.recipes_path, "r", encoding="utf-8") as f:
            self.recipes = json.load(f)

        self.recipe_map = {r["id"]: r for r in self.recipes}
        self.doc_texts = [self._prepare_document_text(r) for r in self.recipes]
        self.recipe_ids = [r["id"] for r in self.recipes]

        embeddings = compute_embeddings(self.doc_texts, dimension=self.dimension)
        self.dimension = embeddings.shape[1]

        # Inner product on L2-normalized vectors corresponds to Cosine Similarity
        self.index = faiss.IndexFlatIP(self.dimension)
        self.index.add(embeddings)
        print(f"[VectorStore] Indexed {self.index.ntotal} recipes in FAISS vector store.")

    def search(
        self,
        query: str,
        top_k: int = 3,
        is_jain: Optional[bool] = None,
        category: Optional[str] = None
    ) -> List[Tuple[Dict[str, Any], float]]:
        """
        Search for top_k most relevant recipes using FAISS similarity.
        Returns list of (recipe_dict, similarity_score).
        """
        if self.index is None or self.index.ntotal == 0:
            return []

        query_vec = compute_embeddings([query], dimension=self.dimension)
        fetch_k = min(len(self.recipes), max(top_k * 3, 10))
        scores, indices = self.index.search(query_vec, fetch_k)

        results = []
        for rank, idx in enumerate(indices[0]):
            if idx < 0 or idx >= len(self.recipe_ids):
                continue
            rec_id = self.recipe_ids[idx]
            rec = self.recipe_map[rec_id]
            score = float(scores[0][rank])

            # Apply dietary filter if requested
            if is_jain and not rec.get("dietary", {}).get("is_jain_friendly", False):
                continue
            if category and category.lower() not in rec.get("category", "").lower():
                continue

            results.append((rec, score))
            if len(results) >= top_k:
                break

        return results

# Singleton instance for the application
_vector_store_instance = None

def get_vector_store() -> RecipeVectorStore:
    global _vector_store_instance
    if _vector_store_instance is None:
        _vector_store_instance = RecipeVectorStore()
    return _vector_store_instance
