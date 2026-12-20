"""
Dataset builder for 30 authentic Gujarati recipes.
Generates backend/datasets/recipes.json with complete metadata,
multilingual names, ingredients, scaling data, steps, and tips.
"""
import json
import os

recipes = [
    {
        "id": "surti-locho",
        "english_name": "Surti Locho",
        "gujarati_name": "સુરતી લોચો",
        "hindi_name": "सुरती लोचो",
        "category": "Farsan",
        "difficulty": "Easy",
        "prep_time_minutes": 20,
        "cook_time_minutes": 20,
        "serving_size": 4,
        "regional_style": "Surati",
        "description": "A world-famous street food from Surat, born as an accidental soft dhokla. Light, fluffy, savory steamed chickpea dal delicacy served piping hot drizzled with groundnut oil, spicy locho masala, chopped onions, and nylon sev.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Chana Dal (Bengal gram)", "quantity": 1.0, "unit": "cup", "notes": "Soaked for 5 hours", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Poha (Flattened rice)", "quantity": 0.25, "unit": "cup", "notes": "Rinsed and drained", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ginger-Green Chili Paste", "quantity": 1.0, "unit": "tbsp", "notes": "Freshly crushed", "is_jain_friendly": False, "jain_substitute": "Green chili paste with hing"},
            {"item": "Turmeric Powder (Haldi)", "quantity": 0.5, "unit": "tsp", "notes": "For golden color", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Asafoetida (Hing)", "quantity": 0.25, "unit": "tsp", "notes": "Compounded hing", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Eno Fruit Salt / Baking Soda", "quantity": 1.0, "unit": "tsp", "notes": "Add right before steaming", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Groundnut Oil (Singtel)", "quantity": 2.0, "unit": "tbsp", "notes": "For drizzle & batter", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Locho Masala", "quantity": 1.5, "unit": "tsp", "notes": "Black salt, roasted cumin, red chili, amchur", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Nylon Sev", "quantity": 0.5, "unit": "cup", "notes": "For crispy topping", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Fresh Coriander", "quantity": 2.0, "unit": "tbsp", "notes": "Finely chopped", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Wash and soak chana dal in water for 4 to 5 hours. Rinse poha in water and keep aside for 10 minutes.",
            "Drain soaked chana dal and grind with soaked poha, green chilies, ginger, turmeric, hing, and water to a runny batter (thinner than dhokla batter).",
            "Whisk vigorously for 3 minutes to incorporate air. Add salt, 1 tablespoon groundnut oil, and 1 teaspoon lemon juice.",
            "Preheat a steamer with 2 cups of water. Grease a shallow steaming plate with oil.",
            "Right before steaming, add 1 tsp Eno fruit salt to the batter, pour 1 tsp water over it to activate, and stir gently in one direction.",
            "Pour batter immediately into the greased plate. Steam on high flame for 15-18 minutes until a soft, custardy cake forms (not firm like dhokla).",
            "Scoop hot locho into bowls, drizzle generously with warm raw groundnut oil (or melted butter for butter locho), sprinkle locho masala, nylon sev, and fresh coriander.",
            "Serve steaming hot with spicy green chutney and lemon wedges."
        ],
        "cooking_tips": [
            "Do not overcook; the authentic texture of locho must remain gooey and melt-in-mouth.",
            "Authentic Surat street vendors use cold-pressed Singtel (groundnut oil) for the distinct fragrant aroma.",
            "For Jain version, omit ginger and substitute with dry ginger powder (sonth) or extra hing."
        ],
        "variations": ["Butter Locho", "Cheese Locho", "Garlic Butter Locho", "Schezwan Locho"],
        "image_url": "https://images.unsplash.com/photo-1601050690597-df0568f70950?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "sev-khamani",
        "english_name": "Sev Khamani",
        "gujarati_name": "સેવ ખમણી",
        "hindi_name": "सेव खमनी",
        "category": "Farsan",
        "difficulty": "Easy",
        "prep_time_minutes": 15,
        "cook_time_minutes": 15,
        "serving_size": 4,
        "regional_style": "Surati",
        "description": "A delightful Surati snack made from crumbled steamed chana dal dhokla tempered with mustard seeds, sesame, green chilies, and garlic, garnished with pomegranate pearls and crunchy sev.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Chana Dal (or Leftover Khaman)", "quantity": 1.0, "unit": "cup", "notes": "Soaked and coarsely ground or 2 cups crumbled khaman", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard Seeds (Rai)", "quantity": 1.0, "unit": "tsp", "notes": "For tempering", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "White Sesame Seeds (Til)", "quantity": 1.0, "unit": "tbsp", "notes": "Nutty aroma", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Green Chilies & Ginger", "quantity": 1.0, "unit": "tbsp", "notes": "Finely minced", "is_jain_friendly": False, "jain_substitute": "Green chili paste with hing"},
            {"item": "Garlic (optional)", "quantity": 1.0, "unit": "tsp", "notes": "Traditional Surati style", "is_jain_friendly": False, "jain_substitute": "Skip for Jain / Swaminarayan"},
            {"item": "Sugar", "quantity": 1.5, "unit": "tsp", "notes": "For sweet-tangy balance", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Lemon Juice", "quantity": 1.5, "unit": "tbsp", "notes": "Freshly squeezed", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Nylon Sev", "quantity": 0.75, "unit": "cup", "notes": "Crispy topping", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Pomegranate Pearls", "quantity": 0.25, "unit": "cup", "notes": "Juicy ruby garnish", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Fresh Grated Coconut", "quantity": 2.0, "unit": "tbsp", "notes": "For garnish", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "If using raw chana dal, soak 4 hours, grind coarsely with ginger-green chilies, steam for 15 minutes, and crumble once cooled.",
            "Heat 2 tbsp oil in a wide pan or kadai. Splutter mustard seeds, then add sesame seeds, asafoetida, curry leaves, and minced chilies.",
            "Add 1/4 cup water, sugar, and turmeric powder to the pan to create a flavorful tempering syrup.",
            "Add the crumbled chana dal khamani into the hot syrup. Mix thoroughly over low flame for 2-3 minutes until soft and moist.",
            "Stir in lemon juice and chopped coriander leaves.",
            "Transfer onto serving plates. Heap generously with nylon sev, fresh grated coconut, and sweet pomegranate seeds."
        ],
        "cooking_tips": [
            "Adding a splash of water to the vaghar (tempering) ensures the khamani turns out juicy and succulent, never dry.",
            "You can use crumbled leftover nylon khaman for a quick 5-minute snack."
        ],
        "variations": ["Jain Sev Khamani (no garlic/ginger)", "Cheesy Sev Khamani"],
        "image_url": "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "khaman-dhokla",
        "english_name": "Khaman Dhokla",
        "gujarati_name": "ખમણ ઢોકળા",
        "hindi_name": "खमण ढोकला",
        "category": "Farsan",
        "difficulty": "Easy",
        "prep_time_minutes": 10,
        "cook_time_minutes": 18,
        "serving_size": 4,
        "regional_style": "Ahmedabadi",
        "description": "Authentic Gujarati steamed gram flour (besan) sponge cakes that are spongy, airy, and soaked in sweet-tangy mustard and green chili tadka water.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Besan (Gram Flour)", "quantity": 1.5, "unit": "cup", "notes": "Fine besan, sifted", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Semolina (Sooji / Rava)", "quantity": 1.0, "unit": "tbsp", "notes": "For structural texture", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Citric Acid (Nimbu ke Phool)", "quantity": 0.5, "unit": "tsp", "notes": "Or 2 tbsp lemon juice", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sugar", "quantity": 2.0, "unit": "tbsp", "notes": "Essential Gujarati balance", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ginger-Green Chili Paste", "quantity": 1.0, "unit": "tsp", "notes": "Fine paste", "is_jain_friendly": False, "jain_substitute": "Green chili paste only"},
            {"item": "Eno Fruit Salt", "quantity": 1.0, "unit": "tsp", "notes": "Regular unflavored", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard Seeds", "quantity": 1.0, "unit": "tsp", "notes": "For tadka", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Curry Leaves & Green Chilies", "quantity": 8.0, "unit": "leaves", "notes": "Slit chilies", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Fresh Coriander & Coconut", "quantity": 2.0, "unit": "tbsp", "notes": "Finely chopped", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "In a bowl, dissolve sugar, citric acid, salt, and ginger-green chili paste in 3/4 cup water.",
            "Gradually whisk sifted besan and semolina into the spiced water until a lump-free, smooth, pourable batter forms. Rest for 10 minutes.",
            "Add 1 tbsp oil to the batter and whisk for 2 minutes. Prepare steamer with water on rolling boil and grease an 8-inch plate.",
            "Sprinkle Eno into the batter with 1 tsp water; whisk briskly for 20 seconds until batter turns pale, frothy, and triples in volume.",
            "Pour into the greased tin immediately and steam on high heat for 15-18 minutes without opening the lid.",
            "In a small pan, heat 1.5 tbsp oil. Add mustard seeds, sesame seeds, slit green chilies, and curry leaves. Add 1/2 cup water and 1 tbsp sugar; bring to a boil.",
            "Cut steamed warm khaman into squares and pour the hot tempering water evenly over all pieces to make them juicy and melt-in-the-mouth.",
            "Garnish with grated coconut and chopped cilantro. Serve with sweet papaya sambharo and fried green chilies."
        ],
        "cooking_tips": [
            "Always sift besan to prevent lumps.",
            "Whisk in one direction when adding Eno and steam immediately on high flame.",
            "Pouring warm tempering water over warm khaman makes them irresistibly juicy."
        ],
        "variations": ["Nylon Khaman", "Vati Dal Khaman", "Sandwich Dhokla"],
        "image_url": "https://images.unsplash.com/photo-1626777552726-4a6b54c97e46?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "nylon-khaman",
        "english_name": "Nylon Khaman",
        "gujarati_name": "નાયલોન ખમણ",
        "hindi_name": "नायलॉन खमण",
        "category": "Farsan",
        "difficulty": "Easy",
        "prep_time_minutes": 10,
        "cook_time_minutes": 15,
        "serving_size": 4,
        "regional_style": "Surati",
        "description": "Ultra-light, gossamer-soft steamed besan cakes famous for their silky nylon-like bounce, balanced sweetness, and refreshing tempered syrup.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Besan (Fine chickpea flour)", "quantity": 1.5, "unit": "cup", "notes": "Double sifted", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Citric Acid", "quantity": 0.75, "unit": "tsp", "notes": "Dissolved in water", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sugar", "quantity": 3.0, "unit": "tbsp", "notes": "Divided between batter and syrup", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Baking Soda", "quantity": 0.75, "unit": "tsp", "notes": "Or 1 packet Eno", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Oil", "quantity": 2.0, "unit": "tbsp", "notes": "Refined peanut or sunflower", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard Seeds & Slit Chilies", "quantity": 1.0, "unit": "tbsp", "notes": "For aromatic vaghar", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Water for Syrup", "quantity": 0.75, "unit": "cup", "notes": "For soaking the sponge", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Whisk water, citric acid, 1.5 tbsp sugar, salt, and turmeric until crystal clear.",
            "Gradually add besan and whisk continuously for 5 minutes until aerated.",
            "Stir in 1 tbsp oil. Set steamer on rolling boil.",
            "Add baking soda, stir gently till frothy, pour into greased plate and steam on high for 15 minutes.",
            "Boil 3/4 cup water with mustard seeds, curry leaves, green chilies, and remaining sugar.",
            "Allow khaman to cool for 5 minutes, cut into squares, and spoon the warm sweet-spicy syrup all over."
        ],
        "cooking_tips": [
            "Nylon khaman needs slightly more moisture in the tempering than regular dhokla to achieve its trademark softness."
        ],
        "variations": ["Masala Nylon Khaman", "Tadka Sev Khaman"],
        "image_url": "https://images.unsplash.com/photo-1626777552726-4a6b54c97e46?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "surti-ghari",
        "english_name": "Surti Ghari",
        "gujarati_name": "સુરતી ઘારી",
        "hindi_name": "सुरती घारी",
        "category": "Mithai",
        "difficulty": "Hard",
        "prep_time_minutes": 30,
        "cook_time_minutes": 40,
        "serving_size": 6,
        "regional_style": "Surati",
        "description": "Surat's iconic royal sweet enjoyed especially on Chandani Padva. Delicate maida pastry discs stuffed with rich mawa, pistachios, almonds, and saffron, deep fried in pure ghee and enveloped in a velvety coating of chilled ghee.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Mawa / Khoya", "quantity": 1.5, "unit": "cup", "notes": "Fresh unsweetened", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Besan (Gram Flour)", "quantity": 2.0, "unit": "tbsp", "notes": "Roasted lightly for filling", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Powdered Sugar", "quantity": 0.75, "unit": "cup", "notes": "Sifted", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Almonds and Pistachios", "quantity": 0.5, "unit": "cup", "notes": "Finely slivered", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Cardamom & Nutmeg Powder", "quantity": 1.0, "unit": "tsp", "notes": "Aromatic spices", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Saffron Strands (Kesar)", "quantity": 1.0, "unit": "pinch", "notes": "Warm milk soaked", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Maida (All-Purpose Flour)", "quantity": 1.0, "unit": "cup", "notes": "For outer puri", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Pure Desi Ghee", "quantity": 2.0, "unit": "cup", "notes": "For frying and outer coating", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Roast mawa on low flame until aromatic and soft. Mix in roasted besan, chopped nuts, cardamom, nutmeg, and kesar. Allow to cool, then fold in powdered sugar.",
            "Divide filling into small smooth disc-shaped balls.",
            "Knead maida with 1 tbsp melted ghee and water to a pliable, smooth dough. Roll into ultra-thin small puris.",
            "Place a filling disc in the center of each puri, gather the edges, seal tightly without creases, and gently flatten into a thick round ghari.",
            "Fry the gharis on very low flame in pure desi ghee until light golden and crisp on the outside. Drain and cool completely.",
            "Whip warm desi ghee until fluffy, then coat each cooled ghari in the thickened ghee until a snow-white blanket forms. Chill until set."
        ],
        "cooking_tips": [
            "Never fry on high heat, otherwise the outer crust will brown while the mawa filling stays uncooked.",
            "Whisking ghee over an ice bath creates the classic thick white outer crust."
        ],
        "variations": ["Kesar Pista Ghari", "Badam Ghari", "Mawa Ghari"],
        "image_url": "https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "gujarati-undhiyu",
        "english_name": "Gujarati Undhiyu",
        "gujarati_name": "ગુજરાતી ઊંધિયું",
        "hindi_name": "गुजराती उंधियू",
        "category": "Shaak & Curries",
        "difficulty": "Hard",
        "prep_time_minutes": 45,
        "cook_time_minutes": 45,
        "serving_size": 6,
        "regional_style": "Surati",
        "description": "The crowned king of Gujarati winter cuisine. A slow-cooked medley of winter vegetables, baby eggplants, purple yam (kand), sweet potatoes, surti papdi, and crispy steamed methi muthias bathed in an aromatic green coconut-coriander-sesame paste.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": False,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Surti Papdi (Flat Beans)", "quantity": 250.0, "unit": "grams", "notes": "Stringed and halved", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Purple Yam (Kand)", "quantity": 150.0, "unit": "grams", "notes": "Diced into cubes", "is_jain_friendly": False, "jain_substitute": "Raw banana cubes (kacha kela)"},
            {"item": "Baby Eggplants (Ravaiya)", "quantity": 6.0, "unit": "pieces", "notes": "Slit into 4 with stem intact", "is_jain_friendly": False, "jain_substitute": "Capsicum / tindora"},
            {"item": "Baby Potatoes", "quantity": 6.0, "unit": "pieces", "notes": "Peeled and slit", "is_jain_friendly": False, "jain_substitute": "Raw banana (kela)"},
            {"item": "Sweet Potato (Shakarkand)", "quantity": 100.0, "unit": "grams", "notes": "Cubed", "is_jain_friendly": False, "jain_substitute": "Green peas and broad beans"},
            {"item": "Fresh Fenugreek (Methi) Muthiya", "quantity": 12.0, "unit": "pieces", "notes": "Crispy fried or steamed", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Fresh Grated Coconut", "quantity": 0.5, "unit": "cup", "notes": "For masala paste", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "White Sesame Seeds (Til)", "quantity": 3.0, "unit": "tbsp", "notes": "Toasted", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Fresh Coriander & Green Garlic", "quantity": 1.0, "unit": "cup", "notes": "Hara lasan finely chopped", "is_jain_friendly": False, "jain_substitute": "Extra coriander + ginger + hing"},
            {"item": "Groundnut Oil", "quantity": 4.0, "unit": "tbsp", "notes": "For authentic richness", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Prepare the Green Masala: Mix grated coconut, roasted sesame seeds, crushed peanuts, chopped fresh coriander, green garlic, green chilies, ginger, carom seeds (ajwain), coriander-cumin powder, turmeric, sugar, and lemon juice.",
            "Stuff the slit baby eggplants and baby potatoes with half of this green masala.",
            "Shallow fry or deep fry the yam (kand), sweet potato, and raw banana cubes until lightly browned. Set aside.",
            "Heat groundnut oil in a heavy clay pot or pressure cooker. Crackle ajwain and generous asafoetida (hing). Add surti papdi, salt, and a pinch of soda to preserve the bright green hue.",
            "Layer the stuffed vegetables, fried root vegetables, remaining green masala, and 1/2 cup of warm water. Cover and slow cook on low flame for 20 minutes.",
            "Gently place the fried methi muthias on top during the last 5 minutes of cooking so they absorb flavor without disintegrating.",
            "Garnish with grated coconut, chopped coriander, and serve hot with hot crispy puris and chilled shrikhand."
        ],
        "cooking_tips": [
            "Adding a tiny pinch of baking soda while cooking the surti papdi keeps the vegetables bright emerald green.",
            "For authentic Jain Undhiyu, substitute potatoes and kand with raw plantain, green peas, and extra methi muthias."
        ],
        "variations": ["Surti Undhiyu (Rich Green Gravy)", "Kathiyawadi Undhiyu (Spicy Red Gravy)", "Matla Undhiyu (Earthen Pot Roast)", "Jain Undhiyu"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "handvo",
        "english_name": "Handvo",
        "gujarati_name": "હાંડવો",
        "hindi_name": "हांडवो",
        "category": "Farsan",
        "difficulty": "Medium",
        "prep_time_minutes": 25,
        "cook_time_minutes": 40,
        "serving_size": 6,
        "regional_style": "Gujarat Classic",
        "description": "Nutritious savory baked or pan-roasted lentil and rice cake enriched with spiced bottle gourd (doodhi), fermented yogurt batter, and a crackling sesame and mustard seed crust.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Handvo Flour Mix (Rice, Chana Dal, Toor Dal, Urad Dal)", "quantity": 2.0, "unit": "cup", "notes": "Coarsely ground", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sour Yogurt (Khatu Dahi)", "quantity": 0.75, "unit": "cup", "notes": "For natural fermentation", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Grated Bottle Gourd (Doodhi / Lauki)", "quantity": 1.5, "unit": "cup", "notes": "Freshly grated", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ginger-Green Chili Paste", "quantity": 1.5, "unit": "tbsp", "notes": "Zesty heat", "is_jain_friendly": False, "jain_substitute": "Green chili paste with hing"},
            {"item": "White Sesame Seeds (Til)", "quantity": 2.0, "unit": "tbsp", "notes": "For crunchy crust", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard Seeds & Ajwain", "quantity": 1.0, "unit": "tsp", "notes": "For tempering", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Eno or Baking Soda", "quantity": 1.0, "unit": "tsp", "notes": "For lightness", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Oil", "quantity": 3.0, "unit": "tbsp", "notes": "Peanut oil preferred", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Mix handvo flour with sour yogurt and warm water to create a thick batter. Ferment in a warm place for 8 hours.",
            "Once fermented, add grated bottle gourd, ginger-green chili paste, turmeric, red chili powder, coriander-cumin powder, sugar, salt, and 1 tbsp oil.",
            "In a heavy bottom pan or traditional handvo cooker, heat 2 tbsp oil. Add mustard seeds, ajwain, sesame seeds, and curry leaves.",
            "Stir Eno into the batter with 1 tsp water until frothy.",
            "Pour the batter into the hot pan over the crackling seeds. Sprinkle extra sesame seeds on top. Cover and cook on low flame for 15-20 minutes until the bottom is deep golden and crisp.",
            "Carefully flip and cook the other side for 10 minutes until both sides are crunchy.",
            "Slice into squares or wedges and serve warm with spicy green chutney and hot tea."
        ],
        "cooking_tips": [
            "Cast iron or non-stick handvo pan yields the crispiest crust.",
            "Grated carrots or fenugreek leaves can be added alongside bottle gourd."
        ],
        "variations": ["Oven-Baked Handvo", "Pan Handvo", "Jain Handvo (Without ginger)"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "patra",
        "english_name": "Patra (Alu Vadi)",
        "gujarati_name": "પાત્રા",
        "hindi_name": "पात्रा",
        "category": "Farsan",
        "difficulty": "Medium",
        "prep_time_minutes": 25,
        "cook_time_minutes": 25,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Tender colocasia (taro) leaves smeared with a spiced, sweet-and-sour besan paste, rolled into tight pinwheels, steamed, sliced, and pan-crisped with sesame seeds and mustard tempering.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Colocasia Leaves (Arbi ke Patte / Patra Na Paan)", "quantity": 8.0, "unit": "leaves", "notes": "Cleaned and central thick veins de-veined", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Besan (Gram Flour)", "quantity": 1.5, "unit": "cup", "notes": "Sifted", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Jaggery (Gor)", "quantity": 3.0, "unit": "tbsp", "notes": "Melted in warm water", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Tamarind Pulp (Amli)", "quantity": 2.0, "unit": "tbsp", "notes": "Counteracts itchiness of leaves", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ginger-Green Chili Paste", "quantity": 1.0, "unit": "tbsp", "notes": "Piquant flavor", "is_jain_friendly": False, "jain_substitute": "Green chili paste with hing"},
            {"item": "White Sesame Seeds", "quantity": 2.0, "unit": "tbsp", "notes": "For tempering", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard Seeds & Curry Leaves", "quantity": 1.0, "unit": "tsp", "notes": "For tadka", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Fresh Grated Coconut", "quantity": 2.0, "unit": "tbsp", "notes": "For garnish", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Wash and thoroughly dry the taro leaves. Using a rolling pin or knife, gently trim and flatten the thick central veins so leaves roll without tearing.",
            "Make a thick, spreadable paste by mixing besan, tamarind pulp, dissolved jaggery, ginger-chili paste, turmeric, red chili powder, coriander-cumin powder, hing, and salt.",
            "Lay the largest leaf flat, dark side down. Smear a generous, even layer of besan paste.",
            "Place another leaf on top (pointed in the opposite direction), spread paste, and repeat with 3-4 leaves.",
            "Fold the sides inward and roll tightly into a cylindrical log. Repeat for remaining leaves.",
            "Place logs in a greased steamer and steam on high for 20 minutes until firm. Cool completely, then slice into 1/2-inch pinwheels.",
            "Heat 2 tbsp oil in a flat pan. Add mustard seeds, sesame seeds, and curry leaves. Pan fry the sliced patra rounds on medium flame until golden and crisp on both sides.",
            "Garnish with freshly grated coconut and coriander."
        ],
        "cooking_tips": [
            "Adequate tamarind or lemon juice is crucial: the acidity eliminates calcium oxalate crystals in taro leaves that cause throat itchiness.",
            "Cooling the steamed roll completely makes slicing neat and prevents crumbling."
        ],
        "variations": ["Steamed Soft Patra", "Crispy Deep-Fried Patra"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "fafda",
        "english_name": "Fafda",
        "gujarati_name": "ફાફડા",
        "hindi_name": "फाफड़ा",
        "category": "Farsan",
        "difficulty": "Hard",
        "prep_time_minutes": 20,
        "cook_time_minutes": 20,
        "serving_size": 4,
        "regional_style": "Kathiyawadi",
        "description": "Crisp, melt-in-mouth golden gram flour ribbons spiked with carom seeds (ajwain), black pepper, and alkaline papad khar. The quintessential Gujarati festive breakfast with jalebi.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Besan (Gram Flour)", "quantity": 2.0, "unit": "cup", "notes": "Special fine milled besan", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Papad Khar (Alkaline Salt)", "quantity": 0.5, "unit": "tsp", "notes": "Dissolved in 1/3 cup warm water (or baking soda)", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Carom Seeds (Ajwain)", "quantity": 1.0, "unit": "tsp", "notes": "Crushed between palms", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Coarse Black Pepper", "quantity": 0.5, "unit": "tsp", "notes": "Freshly cracked", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Oil (Moyan)", "quantity": 3.0, "unit": "tbsp", "notes": "For dough elasticity", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Oil for Deep Frying", "quantity": 3.0, "unit": "cup", "notes": "Peanut oil", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "In a cup, dissolve papad khar and salt in warm water.",
            "In a wide plate (parat), combine besan, ajwain, cracked black pepper, and 3 tbsp oil. Knead gradually with the prepared khar water into a firm, smooth, non-sticky dough.",
            "Knead with the heels of your hands for 8-10 minutes until the dough turns visibly lighter in color and silky smooth.",
            "Pinch a small cylindrical portion of dough. Place it on a clean, ungreased wooden board.",
            "Using the base of your palm, press firmly and slide forward smoothly in one swift motion to form a long, paper-thin ribbon.",
            "Hold a flat thin knife blade nearly parallel to the board and slide gently underneath to lift the ribbon intact.",
            "Deep fry immediately in moderately hot oil on medium flame for 1-2 minutes until crispy and pale yellow (do not let it brown).",
            "Drain and serve hot with fried salted green chilies, grated raw papaya sambharo, and piping hot jalebis."
        ],
        "cooking_tips": [
            "Do not grease the rolling wooden board; friction is necessary for stretching the ribbon.",
            "Papad khar gives fafda its authentic aerated, feather-light crispness."
        ],
        "variations": ["Traditional Dussehra Fafda", "Tikha Fafda"],
        "image_url": "https://images.unsplash.com/photo-1601050690597-df0568f70950?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "jalebi",
        "english_name": "Gujarati Jalebi",
        "gujarati_name": "જલેબી",
        "hindi_name": "जलेबी",
        "category": "Mithai",
        "difficulty": "Hard",
        "prep_time_minutes": 20,
        "cook_time_minutes": 25,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Crisp, golden spiral coils soaked in saffron-infused cardamom sugar syrup. The legendary sweet partner to crispy fafda.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Maida (All-purpose flour)", "quantity": 1.0, "unit": "cup", "notes": "Sifted", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Besan (Gram Flour)", "quantity": 1.0, "unit": "tbsp", "notes": "For structure & golden tint", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sour Yogurt (Dahi)", "quantity": 2.0, "unit": "tbsp", "notes": "For tangy fermentation", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sugar", "quantity": 1.5, "unit": "cup", "notes": "For sugar syrup", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Saffron (Kesar)", "quantity": 1.0, "unit": "pinch", "notes": "For fragrance & color", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Cardamom Powder (Elaichi)", "quantity": 0.5, "unit": "tsp", "notes": "Freshly ground", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Pure Ghee for Frying", "quantity": 2.0, "unit": "cup", "notes": "For authentic sweet aroma", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Whisk maida, besan, sour yogurt, and water into a smooth, thick ribbon-consistency batter. Ferment for 12 hours (or use baking powder for instant version).",
            "Prepare one-string sugar syrup: Boil sugar with 1 cup water, crushed saffron, and cardamom powder until slightly sticky (one string consistency). Keep warm.",
            "Pour batter into a squeeze bottle or cloth jalebi bag with a small nozzle.",
            "Heat ghee in a wide flat-bottomed pan (tawa) on medium flame.",
            "Squeeze batter in concentric spirals from center outward, finishing with a cross line to lock the spirals.",
            "Fry until golden and crunchy on both sides.",
            "Immediately dip the hot crisp jalebis into the warm saffron sugar syrup for 45-60 seconds to absorb sweetness.",
            "Serve warm alongside hot fafda and raw papaya chutney."
        ],
        "cooking_tips": [
            "Frying in a wide, shallow flat pan is essential to prevent spirals from collapsing onto each other.",
            "The syrup must be warm, not boiling, when dunking jalebis."
        ],
        "variations": ["Kesar Jalebi", "Instant Jalebi", "Mawa Jalebi"],
        "image_url": "https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "thepla",
        "english_name": "Methi Thepla",
        "gujarati_name": "મેથીના થેપલા",
        "hindi_name": "मेथी थेपला",
        "category": "Rotli & Breads",
        "difficulty": "Easy",
        "prep_time_minutes": 15,
        "cook_time_minutes": 15,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Soft, paper-thin, spiced whole wheat flatbreads folded with fresh fenugreek (methi) leaves, yogurt, sesame seeds, and mild spices. Gujarat's world-famous travel food with incredible shelf life.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Whole Wheat Flour (Gehu ka Atta)", "quantity": 2.0, "unit": "cup", "notes": "Fine atta", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Fresh Fenugreek Leaves (Methi)", "quantity": 1.5, "unit": "cup", "notes": "Washed and finely chopped", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Gram Flour (Besan)", "quantity": 2.0, "unit": "tbsp", "notes": "For soft texture", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Yogurt (Dahi)", "quantity": 0.25, "unit": "cup", "notes": "Keeps thepla tender for days", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "White Sesame Seeds (Til)", "quantity": 1.0, "unit": "tbsp", "notes": "Nutty taste", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Turmeric, Red Chili & Carom Seeds", "quantity": 1.5, "unit": "tsp", "notes": "Spice blend", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Peanut Oil", "quantity": 3.0, "unit": "tbsp", "notes": "For dough & roasting", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "In a mixing bowl, combine whole wheat flour, besan, chopped methi leaves, sesame seeds, ajwain, turmeric, chili powder, coriander powder, salt, and 2 tbsp oil.",
            "Rub ingredients together with your fingertips until well distributed.",
            "Add yogurt and knead with small amounts of water into a soft, pliable dough. Coat with 1 tsp oil and rest for 10 minutes.",
            "Divide into small lemon-sized balls. Dust with flour and roll into ultra-thin circular discs.",
            "Heat a tawa on medium-high heat. Place rolled thepla and cook for 30 seconds until tiny bubbles appear.",
            "Flip, spread 1/2 tsp oil, flip again and press gently with a spatula until golden spots appear on both sides.",
            "Stack them warm. Serve with sweet mango pickle (chhundo), plain yogurt, or piping hot chai."
        ],
        "cooking_tips": [
            "If making thepla for travel (to last 4-5 days), omit yogurt and knead purely with warm water and generous oil.",
            "Roll as thin as possible for the trademark delicate texture."
        ],
        "variations": ["Mooli Thepla", "Doodhi Thepla", "Travel Thepla (without curd)"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "khakhra",
        "english_name": "Gujarati Khakhra",
        "gujarati_name": "ખાખરા",
        "hindi_name": "खाखरा",
        "category": "Farsan",
        "difficulty": "Medium",
        "prep_time_minutes": 15,
        "cook_time_minutes": 25,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Paper-thin, ultra-crisp whole wheat savory crackers roasted slowly on a tawa using a wooden press. Healthy, zero-guilt, and an all-time Gujarati snack staple.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Whole Wheat Flour", "quantity": 1.5, "unit": "cup", "notes": "Fine atta", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Kasuri Methi or Fresh Fenugreek", "quantity": 2.0, "unit": "tbsp", "notes": "Crushed", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Turmeric & Red Chili Powder", "quantity": 1.0, "unit": "tsp", "notes": "For flavor", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Carom Seeds (Ajwain)", "quantity": 0.5, "unit": "tsp", "notes": "Digestive aid", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Oil", "quantity": 2.0, "unit": "tbsp", "notes": "For pliable dough", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Combine flour, kasuri methi, turmeric, chili powder, ajwain, salt, and 1 tbsp oil.",
            "Knead with water into a smooth, slightly stiff dough. Rest for 15 minutes.",
            "Divide into small marble-sized portions and roll out paper-thin using very light dusting.",
            "Heat a tawa on low heat. Place the thin disc and press continuously with a clean muslin cloth or wooden khakhra press.",
            "Roast gently on both sides on low flame until crisp and golden brown without puffing.",
            "Cool completely and store in airtight containers for up to a month."
        ],
        "cooking_tips": [
            "Keep flame strictly on low and apply continuous, even pressure to ensure uniform crunchiness without burning."
        ],
        "variations": ["Methi Khakhra", "Jeera Khakhra", "Masala Khakhra", "Pani Puri Khakhra"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "dal-dhokli",
        "english_name": "Dal Dhokli",
        "gujarati_name": "દાળ ઢોકળી",
        "hindi_name": "दाल ढोकली",
        "category": "Main Course",
        "difficulty": "Medium",
        "prep_time_minutes": 20,
        "cook_time_minutes": 25,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Comfort in a bowl. Spiced spiced whole-wheat diamond pasta simmered in a sweet, tangy, and mildly spicy toor dal gravy with peanuts, kokum, and ghee tempering.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Toor Dal (Split Pigeon Peas)", "quantity": 1.0, "unit": "cup", "notes": "Boiled and blended smooth", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Whole Wheat Flour (Atta)", "quantity": 1.0, "unit": "cup", "notes": "For dhokli dough", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Besan", "quantity": 1.0, "unit": "tbsp", "notes": "For dough softness", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Peanuts", "quantity": 0.25, "unit": "cup", "notes": "Boiled with dal", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Jaggery (Gor)", "quantity": 2.0, "unit": "tbsp", "notes": "For authentic sweet note", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Kokum or Lemon Juice", "quantity": 4.0, "unit": "pieces", "notes": "For pleasant tanginess", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard Seeds, Cumin, Cloves, Cinnamon", "quantity": 1.0, "unit": "tbsp", "notes": "Tadka spices", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ghee", "quantity": 2.0, "unit": "tbsp", "notes": "For tempering & serving", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Pressure cook toor dal with peanuts until soft, then blend with a hand immersion blender into a smooth consistency.",
            "Add jaggery, kokum, turmeric, red chili powder, coriander powder, salt, and 3 cups of water. Bring the dal to a steady rolling simmer.",
            "Make dhokli dough: Mix wheat flour, besan, ajwain, turmeric, chili powder, salt, and 1 tsp oil with water into a semi-stiff dough.",
            "Roll into thin large circular sheets and cut into diamond shapes using a knife.",
            "Drop the cut dhokli diamonds one by one into the boiling dal so they do not stick together.",
            "Simmer on medium flame for 12-15 minutes until dhoklis are thoroughly cooked through.",
            "Prepare tempering: Heat ghee in a pan, crackle mustard seeds, cumin, cloves, cinnamon, dry red chilies, and curry leaves. Pour sizzle into the dal.",
            "Ladle into bowls, top with a spoonful of warm desi ghee, fresh coriander, and enjoy with steamed rice."
        ],
        "cooking_tips": [
            "Always drop dhokli pieces into actively boiling dal, otherwise they will turn into a soggy dough lump.",
            "Kokum provides an authentic deep fruity tang superior to plain lemon juice."
        ],
        "variations": ["Kathiyawadi Dal Dhokli (Spicier)", "Methi Dhokli in Dal"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "gujarati-kadhi",
        "english_name": "Gujarati Kadhi",
        "gujarati_name": "ગુજરાતી કઢી",
        "hindi_name": "गुजराती कढ़ी",
        "category": "Dal & Kadhi",
        "difficulty": "Easy",
        "prep_time_minutes": 10,
        "cook_time_minutes": 15,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Silk-smooth, thin yogurt and besan soup renowned for its harmonious sweet and sour taste, seasoned with cinnamon, cloves, ginger, and a sizzling ghee vaghar.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Sour Curd / Buttermilk (Khatu Dahi)", "quantity": 1.5, "unit": "cup", "notes": "Whisked smooth", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Besan (Gram Flour)", "quantity": 2.0, "unit": "tbsp", "notes": "Sifted", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Jaggery or Sugar", "quantity": 1.5, "unit": "tbsp", "notes": "Sweet note", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ginger-Green Chili Paste", "quantity": 1.0, "unit": "tsp", "notes": "Mild heat", "is_jain_friendly": False, "jain_substitute": "Green chili paste with sonth"},
            {"item": "Cinnamon Stick & Cloves", "quantity": 2.0, "unit": "pieces", "notes": "Whole spices", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard & Cumin Seeds", "quantity": 1.0, "unit": "tsp", "notes": "Tadka seeds", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Fenugreek Seeds (Methi Dana)", "quantity": 0.25, "unit": "tsp", "notes": "Aromatic bitterness", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Desi Ghee", "quantity": 1.5, "unit": "tbsp", "notes": "For aromatic vaghar", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "In a pot, whisk curd, besan, and 2.5 cups of water until completely smooth without lumps.",
            "Add ginger-chili paste, salt, and jaggery. Bring to a gentle boil on medium heat while stirring continuously to prevent curdling.",
            "Simmer for 8-10 minutes until aromatic and slightly thickened.",
            "Heat ghee in a small pan. Add mustard seeds, cumin, fenugreek seeds, cinnamon, cloves, dry red chilies, hing, and curry leaves.",
            "Pour the crackling ghee tempering into the simmering kadhi. Cover with lid for 2 minutes to trap the aroma.",
            "Garnish with chopped cilantro and serve alongside hot khichdi."
        ],
        "cooking_tips": [
            "Continuous stirring until the first boil prevents the yogurt base from splitting.",
            "Fenugreek seeds (methi dana) in the tempering provide the signature Gujarati kadhi profile."
        ],
        "variations": ["Bhindani Kadhi (Okra Kadhi)", "Fajeto (Mango Kadhi)", "Dapka Kadhi"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "gujarati-khichdi",
        "english_name": "Gujarati Khichdi",
        "gujarati_name": "ગુજરાતી ખીચડી",
        "hindi_name": "गुजराती खिचड़ी",
        "category": "Main Course",
        "difficulty": "Easy",
        "prep_time_minutes": 10,
        "cook_time_minutes": 20,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Soul-satisfying comfort food made with rice and yellow moong dal cooked to a soft, creamy porridge texture, generously enriched with pure desi ghee.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Small Grain Rice (Jeerasar / Gujarat 17)", "quantity": 1.0, "unit": "cup", "notes": "Washed", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Split Yellow Moong Dal", "quantity": 0.5, "unit": "cup", "notes": "Or toor dal for Kathiyawadi", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Turmeric Powder", "quantity": 0.5, "unit": "tsp", "notes": "Golden tint", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Desi Ghee", "quantity": 2.0, "unit": "tbsp", "notes": "For rich finish", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Water", "quantity": 4.5, "unit": "cups", "notes": "For soft texture", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Wash rice and moong dal together until water runs clear. Soak for 15 minutes.",
            "Transfer to a pressure cooker with 4.5 cups water, salt, and turmeric powder.",
            "Cook on medium heat for 4-5 whistles until very soft and creamy.",
            "Allow pressure to release naturally, then whisk lightly with a ladle.",
            "Serve steaming hot topped with a pool of pure desi ghee, Gujarati kadhi, papad, and garlic/mango pickle."
        ],
        "cooking_tips": [
            "Using small grain fragrant Gujarati rice like Jeerasar produces the best comforting texture."
        ],
        "variations": ["Vaghareli Khichdi (Tempered with veggies)", "Kathiyawadi Toor Dal Khichdi", "Panchratna Khichdi"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "ringan-no-olo",
        "english_name": "Ringan No Olo (Kathiyawadi Baingan Bhartha)",
        "gujarati_name": "રીંગણનો ઓળો",
        "hindi_name": "रिंगण नो ओलो",
        "category": "Kathiyawadi",
        "difficulty": "Medium",
        "prep_time_minutes": 15,
        "cook_time_minutes": 25,
        "serving_size": 4,
        "regional_style": "Kathiyawadi",
        "description": "Smoky, rustic Kathiyawadi specialty made from charcoal-roasted large purple eggplants mashed and simmered in copious green garlic, onions, tomatoes, and groundnut oil.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": False,
            "is_vegan": True,
            "has_onion_garlic": True
        },
        "ingredients": [
            {"item": "Large Bhartha Eggplant (Bhartana Ringan)", "quantity": 1.0, "unit": "kg", "notes": "Lightweight, seeds-free", "is_jain_friendly": False, "jain_substitute": None},
            {"item": "Fresh Green Garlic (Lilu Lasan)", "quantity": 1.0, "unit": "cup", "notes": "Finely minced with chives", "is_jain_friendly": False, "jain_substitute": "Hing + ginger"},
            {"item": "Onions", "quantity": 1.5, "unit": "cup", "notes": "Finely chopped", "is_jain_friendly": False, "jain_substitute": "Cabbage / bottle gourd"},
            {"item": "Tomatoes", "quantity": 1.0, "unit": "cup", "notes": "Finely chopped", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Groundnut Oil", "quantity": 4.0, "unit": "tbsp", "notes": "Essential Kathiyawadi amount", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Spices (Kashmiri Red Chili, Dhana Jeeru, Haldi)", "quantity": 2.0, "unit": "tbsp", "notes": "Bold spices", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Rub eggplant with oil, pierce with fork, and roast over an open gas flame or hot charcoal until skin is charred black and flesh is totally tender.",
            "Immerse roasted eggplant in a bowl of water for 1 minute, peel off the charred skin, discard stem, and mash thoroughly with a fork.",
            "Heat groundnut oil in a heavy kadai. Add cumin seeds and generous green garlic and saute until fragrant.",
            "Add chopped onions and green chilies, saute until translucent, then add tomatoes and cook until oil separates.",
            "Add red chili powder, turmeric, coriander-cumin powder, and salt. Mix well.",
            "Add the mashed roasted eggplant and cook on medium flame for 8-10 minutes, stirring occasionally, until flavors infuse and oil glazes the top.",
            "Serve piping hot with rustic Bajra No Rotlo, white butter (makhan), jaggery, and spicy buttermilk."
        ],
        "cooking_tips": [
            "Always pick eggplants that feel light for their size; heavy eggplants are packed with bitter seeds.",
            "Roasting directly on open flame gives the quintessential rustic smoky flavor."
        ],
        "variations": ["Lili Chutney Vado Olo", "Dahi Vado Olo"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "muthiya",
        "english_name": "Methi Muthiya",
        "gujarati_name": "મેથીના મુઠિયા",
        "hindi_name": "मेथी मुठिया",
        "category": "Farsan",
        "difficulty": "Easy",
        "prep_time_minutes": 15,
        "cook_time_minutes": 20,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Wholesome steamed or crispy-fried dumplings made from whole wheat flour, besan, fresh fenugreek leaves, and spices shaped with the fist (muthi).",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Fresh Fenugreek Leaves (Methi)", "quantity": 2.0, "unit": "cup", "notes": "Chopped", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Whole Wheat Flour", "quantity": 1.0, "unit": "cup", "notes": "Coarsely ground preferred", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Besan (Chickpea Flour)", "quantity": 0.5, "unit": "cup", "notes": "For binding", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sugar and Lemon Juice", "quantity": 1.0, "unit": "tbsp", "notes": "Balance bitterness", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard and Sesame Seeds", "quantity": 1.5, "unit": "tbsp", "notes": "For tempering", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Oil", "quantity": 2.0, "unit": "tbsp", "notes": "For softness & tadka", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "In a bowl, mix chopped methi leaves with salt and lemon juice; rest 5 minutes to release water.",
            "Add wheat flour, besan, turmeric, chili powder, sugar, ginger-chili paste, hing, and 1 tbsp oil.",
            "Knead into a soft dough without adding extra water (the methi juices suffice).",
            "Shape into small cylindrical logs using your fist.",
            "Steam in a greased steamer for 15 minutes until a knife inserted comes out clean.",
            "Slice into coins and temper in 1 tbsp hot oil with crackling mustard seeds, sesame seeds, and curry leaves.",
            "Garnish with grated coconut and serve hot."
        ],
        "cooking_tips": [
            "For Undhiyu, deep fry the muthias on low-medium flame instead of steaming so they hold shape inside the curry."
        ],
        "variations": ["Fried Muthiya for Undhiyu", "Doodhi (Bottle Gourd) Muthiya", "Cabbage Muthiya"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "lilva-kachori",
        "english_name": "Lilva Kachori",
        "gujarati_name": "લીલવાની કચોરી",
        "hindi_name": "लीलवा कचौरी",
        "category": "Farsan",
        "difficulty": "Medium",
        "prep_time_minutes": 30,
        "cook_time_minutes": 25,
        "serving_size": 4,
        "regional_style": "Surati",
        "description": "Flaky, golden pastry globes stuffed with a zesty, sweet-and-spicy filling of fresh green pigeon peas (tuvar lilva), coconut, green chilies, and lemon juice.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Fresh Tuvar Lilva (Green Pigeon Peas)", "quantity": 2.0, "unit": "cup", "notes": "Coarsely crushed", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Maida (All-Purpose Flour)", "quantity": 1.5, "unit": "cup", "notes": "For outer crust", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Grated Fresh Coconut", "quantity": 0.25, "unit": "cup", "notes": "For stuffing sweetness", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ginger-Green Chili Paste", "quantity": 1.5, "unit": "tbsp", "notes": "Zesty punch", "is_jain_friendly": False, "jain_substitute": "Green chili paste + hing"},
            {"item": "Garam Masala & Sugar", "quantity": 1.0, "unit": "tsp", "notes": "Authentic flavor", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Oil for Frying", "quantity": 2.0, "unit": "cup", "notes": "For deep frying", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Coarsely pulse fresh tuvar lilva in a food processor without adding water.",
            "Heat 2 tbsp oil in a pan. Add hing, sesame seeds, ginger-chili paste, and the crushed lilva.",
            "Saute for 6-8 minutes until cooked. Add coconut, sugar, lemon juice, garam masala, and coriander. Cool and roll into small filling balls.",
            "Knead maida with hot oil (moyen), salt, and water to a pliable dough. Roll into small rounds.",
            "Enclose a lilva ball inside each round, pinch top closed, and shape into a smooth ball.",
            "Deep fry on slow flame in moderately hot oil for 10-12 minutes until flaky, crisp, and golden.",
            "Serve hot with spicy green chutney and sweet date-tamarind chutney."
        ],
        "cooking_tips": [
            "Frying on low flame ensures the crust turns crisp and flaky rather than soft and doughy."
        ],
        "variations": ["Baked Lilva Kachori", "Matar Kachori"],
        "image_url": "https://images.unsplash.com/photo-1601050690597-df0568f70950?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "khandvi",
        "english_name": "Khandvi",
        "gujarati_name": "ખાંડવી",
        "hindi_name": "खांडवी",
        "category": "Farsan",
        "difficulty": "Hard",
        "prep_time_minutes": 15,
        "cook_time_minutes": 20,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Silk-thin, melt-in-the-mouth gram flour rolls seasoned with buttermilk, ginger, and turmeric, crowned with a crackling mustard, curry leaf, and coconut vaghar.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Besan (Gram Flour)", "quantity": 1.0, "unit": "cup", "notes": "Sifted fine", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sour Yogurt (Dahi)", "quantity": 1.0, "unit": "cup", "notes": "Whisked with 2 cups water into thin buttermilk", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ginger-Green Chili Paste", "quantity": 1.0, "unit": "tsp", "notes": "Strained for smooth texture", "is_jain_friendly": False, "jain_substitute": "Green chili extract + hing"},
            {"item": "Turmeric Powder & Salt", "quantity": 0.5, "unit": "tsp", "notes": "For color", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard Seeds & White Sesame", "quantity": 1.5, "unit": "tbsp", "notes": "Tadka", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Fresh Grated Coconut & Cilantro", "quantity": 3.0, "unit": "tbsp", "notes": "Garnish", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Whisk besan, thin buttermilk, turmeric, salt, and ginger-chili paste in a heavy-bottomed pot until silky and lump-free.",
            "Cook over medium-low heat, stirring constantly with a whisk to prevent lumps.",
            "Cook for 8-10 minutes until the batter turns thick, glossy, and leaves the sides of the pan.",
            "Test by spreading a spoonful on an inverted stainless steel plate; if it rolls cleanly after 30 seconds, it is done.",
            "Working quickly before it cools, spread the hot paste as thin as paper on the back of large stainless steel plates or counter.",
            "Let cool for 5 minutes. Cut into 2-inch wide vertical strips and gently roll tightly into cylinders.",
            "Heat oil in a pan, splutter mustard seeds, sesame, curry leaves, and green chilies. Drizzle hot tempering over the rolls.",
            "Garnish with grated coconut and chopped fresh coriander."
        ],
        "cooking_tips": [
            "Speed is everything: spread the paste immediately while scalding hot; once it cools, it will not spread thinly.",
            "Continuous vigorous stirring prevents lumpy batter."
        ],
        "variations": ["Stuffed Khandvi (Paneer/Coconut)", "Spicy Khandvi"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "kutchi-dabeli",
        "english_name": "Kutchi Dabeli",
        "gujarati_name": "કચ્છી દાબેલી",
        "hindi_name": "कच्छी दाबेली",
        "category": "Farsan",
        "difficulty": "Medium",
        "prep_time_minutes": 20,
        "cook_time_minutes": 15,
        "serving_size": 4,
        "regional_style": "Kutchi",
        "description": "Kutch's world-famous street food burger. Spiced sweet-and-tangy potato mash packed into toasted pav buns with spicy masala peanuts, sweet pomegranate, sev, and garlic-tamarind chutneys.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": False,
            "is_vegan": True,
            "has_onion_garlic": True
        },
        "ingredients": [
            {"item": "Boiled Potatoes", "quantity": 3.0, "unit": "cups", "notes": "Mashed smooth", "is_jain_friendly": False, "jain_substitute": "Boiled raw banana (kacha kela)"},
            {"item": "Dabeli Masala Powder", "quantity": 2.0, "unit": "tbsp", "notes": "Authentic Kutchi blend", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sweet Tamarind-Date Chutney", "quantity": 0.5, "unit": "cup", "notes": "Thick chutney", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Spicy Masala Peanuts (Sing)", "quantity": 0.5, "unit": "cup", "notes": "Dabeli sing", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Pomegranate Pearls", "quantity": 0.5, "unit": "cup", "notes": "Fresh anar", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Nylon Sev", "quantity": 1.0, "unit": "cup", "notes": "For coating", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Pav Buns", "quantity": 8.0, "unit": "buns", "notes": "Fresh bakery buns", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Butter or Oil", "quantity": 3.0, "unit": "tbsp", "notes": "For toasting buns", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "In a pan, heat 1.5 tbsp oil. Add dabeli masala and 2 tbsp sweet chutney. Mix and cook for 1 minute.",
            "Add mashed potatoes and salt. Mix thoroughly on low flame until smooth and aromatic.",
            "Transfer onto a serving plate. Flatten top and garnish elaborately with masala peanuts, pomegranate pearls, chopped fresh coriander, and grated coconut.",
            "Slit a pav bun horizontally, keeping one side joined. Apply spicy red chili-garlic chutney on one inner side and sweet tamarind chutney on the other.",
            "Stuff with a generous scoop of the warm potato filling.",
            "Toast the stuffed bun on a hot tawa with generous butter until warm and slightly crisp on the edges.",
            "Press the open sides into a bowl of crunchy nylon sev so it sticks all around. Serve immediately."
        ],
        "cooking_tips": [
            "For authentic Jain Kutchi Dabeli, replace potatoes with boiled mashed raw bananas; it tastes virtually indistinguishable!"
        ],
        "variations": ["Jain Kela Dabeli", "Cheese Dabeli"],
        "image_url": "https://images.unsplash.com/photo-1601050690597-df0568f70950?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "puran-poli",
        "english_name": "Gujarati Puran Poli (Vedmi)",
        "gujarati_name": "ગુજરાતી વેડમી / પૂરણ પોળી",
        "hindi_name": "गुजराती पूरन पोली",
        "category": "Rotli & Breads",
        "difficulty": "Medium",
        "prep_time_minutes": 25,
        "cook_time_minutes": 25,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Royal festive flatbread filled with a rich, fragrant stuffing of cooked chana dal, jaggery, nutmeg, cardamom, and saffron, generously drenched in pure desi ghee.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Chana Dal", "quantity": 1.0, "unit": "cup", "notes": "Boiled soft and drained", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Jaggery (Gor)", "quantity": 1.0, "unit": "cup", "notes": "Finely chopped", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Cardamom & Nutmeg Powder", "quantity": 1.0, "unit": "tsp", "notes": "Aromatic spices", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Saffron", "quantity": 1.0, "unit": "pinch", "notes": "Fragrant color", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Whole Wheat Flour", "quantity": 1.5, "unit": "cup", "notes": "Fine atta", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Pure Desi Ghee", "quantity": 0.5, "unit": "cup", "notes": "For serving & roasting", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Boil chana dal until soft but not mushy. Drain excess water (use water for delicious Katachi Amti/Dal).",
            "Mash dal in a pan with jaggery and cook on medium flame, stirring constantly until thick and leaves pan sides.",
            "Stir in cardamom, nutmeg, and saffron. Cool completely and divide into round balls (puran).",
            "Knead wheat flour with 1 tbsp ghee and water into a soft, elastic dough.",
            "Flatten a dough ball, place puran ball in the center, wrap and seal edges tightly.",
            "Roll gently into a medium-thick flatbread without letting the filling burst out.",
            "Roast on a hot tawa with generous ghee on both sides until golden brown spots appear and it puffs up.",
            "Serve piping hot with an extra ladle of melted desi ghee poured over the top."
        ],
        "cooking_tips": [
            "Dough must be as soft as the puran filling so that rolling is effortless and seamless."
        ],
        "variations": ["Toor Dal Vedmi", "Sugar Puran Poli"],
        "image_url": "https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "shrikhand",
        "english_name": "Kesar Pista Shrikhand",
        "gujarati_name": "કેસર પિસ્તા શ્રીખંડ",
        "hindi_name": "केसर पिस्ता श्रीखंड",
        "category": "Mithai",
        "difficulty": "Easy",
        "prep_time_minutes": 20,
        "cook_time_minutes": 0,
        "serving_size": 6,
        "regional_style": "Gujarat Classic",
        "description": "Luscious, creamy dessert made from thick hung curd (chakka) whipped with powdered sugar, saffron milk, cardamom, and toasted pistachios.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Fresh Plain Yogurt / Curd", "quantity": 1.0, "unit": "kg", "notes": "Hung for 6-8 hours into thick chakka", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Powdered Sugar", "quantity": 0.75, "unit": "cup", "notes": "Adjust to taste", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Saffron Strands (Kesar)", "quantity": 1.0, "unit": "pinch", "notes": "Dissolved in 2 tbsp warm milk", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Cardamom Powder", "quantity": 0.5, "unit": "tsp", "notes": "Freshly crushed", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Pistachios and Almonds", "quantity": 3.0, "unit": "tbsp", "notes": "Slivered", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Tie fresh yogurt in a muslin cloth and hang over a bowl in the refrigerator for 6 to 8 hours to drain out all whey completely.",
            "Transfer the dense, velvety hung curd (chakka) into a mixing bowl.",
            "Pass through a fine mesh sieve or whip with a whisk until glossy and silky.",
            "Add powdered sugar, saffron-infused milk, and cardamom powder.",
            "Fold gently until thoroughly incorporated and smooth.",
            "Fold in half the slivered pistachios and almonds. Chill in refrigerator for at least 2 hours.",
            "Garnish with remaining nuts and saffron strands. Serve chilled alongside hot puris."
        ],
        "cooking_tips": [
            "Hanging curd inside the refrigerator prevents it from turning sour.",
            "Sieving through a fine strainer gives a salon-smooth texture without electric blenders."
        ],
        "variations": ["Amrakhand (Mango)", "Rajbhog Shrikhand", "Dry Fruit Shrikhand"],
        "image_url": "https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "basundi",
        "english_name": "Gujarati Basundi",
        "gujarati_name": "ગુજરાતી બાસુંદી",
        "hindi_name": "गुजराती बासुंदी",
        "category": "Mithai",
        "difficulty": "Medium",
        "prep_time_minutes": 10,
        "cook_time_minutes": 45,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Rich, creamy condensed whole milk slow-simmered until reduced to half, scented with saffron, nutmeg, and cardamom, and loaded with crunchy slivered dry fruits.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Full Cream Whole Milk", "quantity": 1.5, "unit": "liters", "notes": "Buffalo or cow full fat", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sugar", "quantity": 0.5, "unit": "cup", "notes": "To taste", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Saffron (Kesar)", "quantity": 1.0, "unit": "pinch", "notes": "Warm milk soaked", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Cardamom & Nutmeg Powder", "quantity": 1.0, "unit": "tsp", "notes": "Fragrant spice blend", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Almonds, Pistachios, Charoli", "quantity": 0.25, "unit": "cup", "notes": "Slivered", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Bring full-fat milk to a boil in a wide, heavy-bottomed pan or kadai.",
            "Lower heat to medium and simmer, scraping milk solids (malai) from sides and stirring bottom regularly.",
            "Continue simmering until reduced to roughly half its original volume (thick and creamy).",
            "Add sugar, saffron milk, cardamom, nutmeg, and slivered nuts.",
            "Simmer for another 5 minutes until sugar dissolves completely.",
            "Cool to room temperature, then chill in the refrigerator.",
            "Serve cold with hot fried puris during celebratory feasts."
        ],
        "cooking_tips": [
            "Use a wide pan; greater surface area speeds up reduction.",
            "Adding charoli (chironji seeds) gives the quintessential authentic Gujarati festive touch."
        ],
        "variations": ["Sitaphal (Custard Apple) Basundi", "Angoor Basundi"],
        "image_url": "https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "mohanthal",
        "english_name": "Traditional Mohanthal",
        "gujarati_name": "મોહનથાળ",
        "hindi_name": "मोहनथाल",
        "category": "Mithai",
        "difficulty": "Hard",
        "prep_time_minutes": 20,
        "cook_time_minutes": 35,
        "serving_size": 8,
        "regional_style": "Gujarat Classic",
        "description": "Rich, grainy, traditional Gujarati sweet fudge made from coarsely roasted gram flour (besan) infused with milk and ghee (dhabo), simmered in saffron sugar syrup and cardamom.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Coarse Besan (Ladu Besan)", "quantity": 2.0, "unit": "cup", "notes": "Grainy chickpea flour", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Desi Ghee", "quantity": 1.0, "unit": "cup", "notes": "Pure melted ghee", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Warm Milk", "quantity": 4.0, "unit": "tbsp", "notes": "For giving dhabo (granules)", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sugar", "quantity": 1.25, "unit": "cup", "notes": "For 1.5 string syrup", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mawa / Khoya (Optional)", "quantity": 0.5, "unit": "cup", "notes": "For extra richness", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Cardamom, Nutmeg & Saffron", "quantity": 1.5, "unit": "tsp", "notes": "Spice blend", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Pistachios & Almonds", "quantity": 2.0, "unit": "tbsp", "notes": "Garnish", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "In a wide bowl, rub coarse besan with 3 tbsp warm ghee and 3 tbsp warm milk with palms (Dhabo process) to create uniform granules. Rest 15 minutes, then pass through a coarse sieve.",
            "Melt remaining ghee in a heavy kadai, add granular besan, and roast over low flame for 18-20 minutes until golden brown and intensely aromatic.",
            "Stir in mawa and 2 tbsp warm milk; the mixture will froth up creating fine porous granules. Take off heat.",
            "Make sugar syrup: Boil sugar with 3/4 cup water, saffron, and cardamom until 1.5-string consistency is reached.",
            "Pour hot syrup into the roasted besan mixture and stir continuously until it thickens.",
            "Pour into a greased thali, garnish with slivered nuts, let cool, and cut into squares."
        ],
        "cooking_tips": [
            "The 'Dhabo' process is the true secret behind the signature melt-in-mouth grainy texture of traditional Gujarati Mohanthal."
        ],
        "variations": ["Kesar Mohanthal", "Without Mawa Traditional Mohanthal"],
        "image_url": "https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "sukhdi",
        "english_name": "Gujarati Sukhdi (Gor Papdi)",
        "gujarati_name": "સુખડી / ગોળ પાપડી",
        "hindi_name": "सुखड़ी / गुड़ पापड़ी",
        "category": "Mithai",
        "difficulty": "Easy",
        "prep_time_minutes": 5,
        "cook_time_minutes": 12,
        "serving_size": 6,
        "regional_style": "Mahudi Special",
        "description": "Fabulous melt-in-mouth 3-ingredient traditional Gujarati sweet made with whole wheat flour, pure desi ghee, and jaggery. Famous as the sacred prasad of Mahudi Jain temple.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Whole Wheat Flour (Atta)", "quantity": 1.0, "unit": "cup", "notes": "Fine or medium", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Pure Desi Ghee", "quantity": 0.5, "unit": "cup", "notes": "High quality ghee", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Organic Jaggery (Gor)", "quantity": 0.75, "unit": "cup", "notes": "Soft, finely chopped", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Nutmeg & Cardamom (optional)", "quantity": 0.5, "unit": "tsp", "notes": "For aroma", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Melt ghee in a heavy kadai on medium-low flame.",
            "Add wheat flour and roast continuously on low heat for 8-10 minutes until golden brown, aromatic, and ghee separates from the sides.",
            "Turn OFF the flame immediately.",
            "Add finely chopped jaggery to the hot roasted flour. Stir vigorously until jaggery melts completely into a smooth fudge from the residual heat.",
            "Transfer onto a greased plate and press flat using the flat bottom of a steel katori.",
            "While still warm, mark diamond or square cuts with a knife. Allow to cool before separating pieces."
        ],
        "cooking_tips": [
            "Crucial: Always turn off the flame before adding jaggery; cooking jaggery on heat will make the sukhdi chewy and hard instead of soft."
        ],
        "variations": ["Mahudi Style Sukhdi", "Dry Fruit Sukhdi"],
        "image_url": "https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "khichu",
        "english_name": "Papdi No Lot (Khichu)",
        "gujarati_name": "ખીચું / પાપડીનો લોટ",
        "hindi_name": "खीचू",
        "category": "Farsan",
        "difficulty": "Easy",
        "prep_time_minutes": 5,
        "cook_time_minutes": 10,
        "serving_size": 2,
        "regional_style": "Gujarat Classic",
        "description": "Steaming hot, velvety rice flour porridge flavored with cumin, green chilies, and carom seeds, served drenched in raw groundnut oil and fiery red methi sambhar masala.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Rice Flour (Chawal ka Atta)", "quantity": 1.0, "unit": "cup", "notes": "Fine", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Water", "quantity": 2.5, "unit": "cups", "notes": "For steaming", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Cumin Seeds (Jeera)", "quantity": 1.0, "unit": "tsp", "notes": "Whole seeds", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ajwain (Carom Seeds)", "quantity": 0.5, "unit": "tsp", "notes": "Aromatic digestive", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Green Chilies", "quantity": 2.0, "unit": "pieces", "notes": "Finely minced", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Papad Khar / Baking Soda", "quantity": 0.5, "unit": "tsp", "notes": "For soft fluffiness", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Cold Pressed Groundnut Oil (Singtel)", "quantity": 2.0, "unit": "tbsp", "notes": "For topping", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Methi Sambhar / Achar Masala", "quantity": 1.0, "unit": "tbsp", "notes": "For spicy garnish", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "In a heavy pot, bring 2.5 cups of water to a rolling boil with cumin seeds, ajwain, minced green chilies, papad khar, and salt.",
            "Lower flame. Pour rice flour slowly in a steady stream while stirring vigorously with a wooden rolling pin (velan) in one direction to prevent lumps.",
            "Cover tightly and steam on very low flame for 6-8 minutes until glossy and translucent.",
            "Scoop hot khichu into bowls, make a small well in the center, pour raw groundnut oil generously, and dust with fiery achar masala.",
            "Eat immediately while piping hot."
        ],
        "cooking_tips": [
            "Use the back of a wooden rolling pin (velan) to stir without creating lumps."
        ],
        "variations": ["Bajri No Khichu", "Jowar Khichu", "Millet Khichu"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "sev-tameta",
        "english_name": "Kathiyawadi Sev Tameta Nu Shaak",
        "gujarati_name": "સેવ ટામેટાનું શાક",
        "hindi_name": "सेव टमाटर की सब्जी",
        "category": "Kathiyawadi",
        "difficulty": "Easy",
        "prep_time_minutes": 10,
        "cook_time_minutes": 15,
        "serving_size": 4,
        "regional_style": "Kathiyawadi",
        "description": "Zesty, spicy, and tangy tomato curry simmered with jaggery and spices, finished with a generous crown of crunchy thick Gujarati ratlami or gathiya sev.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Ripe Red Tomatoes", "quantity": 4.0, "unit": "large", "notes": "Finely chopped", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Thick Gujarati Sev / Gathiya", "quantity": 1.0, "unit": "cup", "notes": "Ratlami or moti sev", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ginger-Green Chili Paste", "quantity": 1.0, "unit": "tbsp", "notes": "Zesty", "is_jain_friendly": False, "jain_substitute": "Green chili paste + hing"},
            {"item": "Jaggery (Gor)", "quantity": 1.5, "unit": "tbsp", "notes": "Balances tomato acidity", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard, Cumin, Hing", "quantity": 1.0, "unit": "tsp", "notes": "Tadka blend", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Kashmiri Red Chili Powder & Dhana Jeeru", "quantity": 2.0, "unit": "tsp", "notes": "Vibrant color", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Groundnut Oil", "quantity": 2.0, "unit": "tbsp", "notes": "Peanut oil", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Heat oil in a kadai. Crackle mustard seeds, cumin seeds, and a generous pinch of hing.",
            "Add ginger-green chili paste and curry leaves; saute for 30 seconds.",
            "Add chopped tomatoes, turmeric, red chili powder, coriander-cumin powder, and salt.",
            "Cover and cook on medium flame for 6-8 minutes until tomatoes turn soft and pulpy.",
            "Add 1/2 cup water and jaggery; simmer for 3 minutes to build a rich, glossy gravy.",
            "Add half of the thick sev just before serving so it absorbs gravy while retaining texture.",
            "Garnish with chopped coriander and remaining crisp sev on top. Serve with hot phulkas or bhakhri."
        ],
        "cooking_tips": [
            "Add the sev right before eating; if added too early, it will soak all gravy and become mushy."
        ],
        "variations": ["Kathiyawadi Lasaniya Sev Tameta", "Jain Sev Tameta"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "batata-poha",
        "english_name": "Gujarati Batata Poha",
        "gujarati_name": "બટાકા પૌંઆ",
        "hindi_name": "बटाटा पोहा",
        "category": "Breakfast",
        "difficulty": "Easy",
        "prep_time_minutes": 10,
        "cook_time_minutes": 10,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Fluffy flattened rice tossed with golden potatoes, crunchy roasted peanuts, mustard seeds, turmeric, green chilies, and a bright squeeze of lemon juice with sev.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": False,
            "is_vegan": True,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Thick Poha (Flattened rice)", "quantity": 2.0, "unit": "cups", "notes": "Rinsed and drained", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Potatoes (Batata)", "quantity": 1.0, "unit": "medium", "notes": "Peeled and finely diced", "is_jain_friendly": False, "jain_substitute": "Green peas (Vatana Poha)"},
            {"item": "Peanuts", "quantity": 3.0, "unit": "tbsp", "notes": "Raw, fried crisp", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Mustard Seeds & Curry Leaves", "quantity": 1.0, "unit": "tbsp", "notes": "Tadka", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Green Chilies", "quantity": 2.0, "unit": "pieces", "notes": "Slit", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Sugar & Lemon Juice", "quantity": 1.0, "unit": "tbsp", "notes": "Sweet & tangy balance", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Nylon Sev", "quantity": 0.5, "unit": "cup", "notes": "For crispy topping", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Rinse poha in a colander under running water for 30 seconds; drain completely and let sit for 5 minutes. Gently fluff with a fork.",
            "Toss drained poha with turmeric powder, salt, and 1 tsp sugar.",
            "Heat oil in a pan. Fry peanuts until crunchy, then add mustard seeds, cumin, hing, green chilies, and curry leaves.",
            "Add diced potatoes and a pinch of salt; cover and cook on low heat for 5 minutes until potatoes are soft.",
            "Add the seasoned poha and mix gently with a flat spatula to avoid breaking rice flakes.",
            "Cover and steam on low flame for 2-3 minutes.",
            "Drizzle with fresh lemon juice, top with chopped coriander, pomegranate seeds, and crunchy sev."
        ],
        "cooking_tips": [
            "Do not over-soak poha in water; a quick rinse in a colander ensures fluffy, separate grains."
        ],
        "variations": ["Kanda Batata Poha", "Vatana Poha (Green Peas - Jain friendly)"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "gujarati-dal",
        "english_name": "Gujarati Khati Meethi Dal",
        "gujarati_name": "ગુજરાતી ખાટી મીઠી દાળ",
        "hindi_name": "गुजराती दाल",
        "category": "Dal & Kadhi",
        "difficulty": "Easy",
        "prep_time_minutes": 10,
        "cook_time_minutes": 25,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Celebrated thin, aromatic toor dal infused with jaggery, lemon juice, peanuts, dried kokum, fresh ginger, and an intoxicating ghee tempering of cloves and mustard.",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Toor Dal (Split Pigeon Peas)", "quantity": 1.0, "unit": "cup", "notes": "Boiled & blended", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Raw Peanuts", "quantity": 2.0, "unit": "tbsp", "notes": "Boiled with dal", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Jaggery (Gor)", "quantity": 2.0, "unit": "tbsp", "notes": "Sweetness", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Lemon Juice or Kokum", "quantity": 1.5, "unit": "tbsp", "notes": "Bright tang", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Ginger-Green Chili Paste", "quantity": 1.0, "unit": "tsp", "notes": "Subtle warmth", "is_jain_friendly": False, "jain_substitute": "Green chili + sonth"},
            {"item": "Cloves, Cinnamon, Mustard, Cumin", "quantity": 1.0, "unit": "tbsp", "notes": "Whole spices", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Desi Ghee", "quantity": 1.5, "unit": "tbsp", "notes": "For tempering", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Pressure cook toor dal with peanuts and 2.5 cups water for 4 whistles.",
            "Blend smoothly with a hand blender. Add jaggery, lemon juice, ginger-chili paste, turmeric, red chili powder, coriander-cumin powder, salt, and 1.5 cups water.",
            "Simmer on medium heat for 10 minutes until aromatic.",
            "Heat ghee in a pan. Splutter mustard seeds, cumin, fenugreek seeds, cloves, cinnamon stick, dry red chilies, and curry leaves.",
            "Pour the sizzling ghee vaghar into the boiling dal.",
            "Simmer for another 3 minutes. Garnish with cilantro and serve with hot rice (Bhat) and ghee."
        ],
        "cooking_tips": [
            "Simmering the dal for a solid 10-15 minutes helps the sweet, sour, and spicy flavors meld into harmony."
        ],
        "variations": ["Lagnani Dal (Wedding Style Dal)", "Jain Gujarati Dal"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    },
    {
        "id": "rotli",
        "english_name": "Gujarati Phulka Rotli",
        "gujarati_name": "ગુજરાતી રોટલી (ફૂલકા)",
        "hindi_name": "गुजराती रोटली",
        "category": "Rotli & Breads",
        "difficulty": "Medium",
        "prep_time_minutes": 15,
        "cook_time_minutes": 15,
        "serving_size": 4,
        "regional_style": "Gujarat Classic",
        "description": "Paper-thin, feather-light whole wheat flatbreads that puff into spherical balloons on direct flame, smeared luxuriously with pure desi ghee (Chopdeli Rotli).",
        "dietary": {
            "is_vegetarian": True,
            "is_jain_friendly": True,
            "is_vegan": False,
            "has_onion_garlic": False
        },
        "ingredients": [
            {"item": "Fine Whole Wheat Flour (Rotli no Lot)", "quantity": 2.0, "unit": "cups", "notes": "Sifted very fine", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Oil (Moyan)", "quantity": 1.0, "unit": "tbsp", "notes": "For silky dough", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Lukewarm Water", "quantity": 0.75, "unit": "cup", "notes": "For kneading", "is_jain_friendly": True, "jain_substitute": None},
            {"item": "Desi Ghee", "quantity": 2.0, "unit": "tbsp", "notes": "For applying on hot rotli", "is_jain_friendly": True, "jain_substitute": None}
        ],
        "instructions": [
            "Knead wheat flour with 1 tbsp oil, pinch of salt, and lukewarm water into a soft, elastic dough.",
            "Knead vigorously for 5 minutes, grease with a drop of oil, and rest covered for 15 minutes.",
            "Divide into small marble-sized balls (loya).",
            "Roll using a light dusting of flour into an ultra-thin, even circle (transparent thin).",
            "Place on a medium-hot tawa. Flip after 15 seconds when tiny bubbles appear.",
            "Cook the second side for 30 seconds, then place directly over an open gas flame; it will puff up into a round balloon instantly.",
            "Smear the soft side with pure desi ghee (chopdeli rotli) and fold into a triangle."
        ],
        "cooking_tips": [
            "Gujarati rotlis are distinctively much thinner than regular North Indian chapattis.",
            "Always knead with warm water for velvety softness that lasts all day."
        ],
        "variations": ["Bhakri (Thick crispy bread)", "Padvali Rotli (Double layered)", "Bajra No Rotlo"],
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=800&q=80"
    }
]

def main():
    os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)
    target_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "recipes.json")
    with open(target_file, "w", encoding="utf-8") as f:
        json.dump(recipes, f, ensure_ascii=False, indent=2)
    print(f"Successfully generated {len(recipes)} authentic recipes in {target_file}")

if __name__ == "__main__":
    main()
