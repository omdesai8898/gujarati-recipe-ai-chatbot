"""
Gujarati Transliteration & Romanized Gujarati Interpreter.
Converts phonetic Romanized Gujarati (Gujlish) like 'Locho kem banavvo?'
into authentic Gujarati script 'લોચો કેમ બનાવવો?' and extracts culinary intent.
"""
import re
from typing import Tuple, Optional

# Common Romanized Gujarati culinary vocabulary & word map
GUJLISH_WORD_MAP = {
    # Actions & Verbs
    "kem": "કેમ",
    "kevi": "કેવી",
    "rite": "રીતે",
    "banavvo": "બનાવવો",
    "banavvi": "બનાવવી",
    "banavvu": "બનાવવું",
    "banavani": "બનાવવાની",
    "rit": "રીત",
    "aapo": "આપો",
    "batao": "બતાવો",
    "kaho": "કહો",
    "shikhavo": "શીખવો",
    "kaho": "કહો",
    "su": "શું",
    "shu": "શું",
    "joiye": "જોઈએ",
    "joiyechhe": "જોઈએ છે",
    "chhe": "છે",
    "chhey": "છે",
    "che": "છે",
    "nathi": "નથી",
    "mate": "માટે",
    "ma": "માં",
    "thi": "થી",
    "sathe": "સાથે",
    "ne": "ને",
    "ane": "અને",
    "kai": "કઈ",
    "khatri": "ખાતરી",

    # Dishes
    "locho": "લોચો",
    "khamani": "ખમણી",
    "khaman": "ખમણ",
    "dhokla": "ઢોકળા",
    "ghari": "ઘારી",
    "undhiyu": "ઊંધિયું",
    "undhiyo": "ઊંધિયું",
    "handvo": "હાંડવો",
    "patra": "પાત્રા",
    "fafda": "ફાફડા",
    "jalebi": "જલેબી",
    "thepla": "થેપલા",
    "khakhra": "ખાખરા",
    "dal": "દાળ",
    "dhokli": "ઢોકળી",
    "kadhi": "કઢી",
    "khichdi": "ખીચડી",
    "ringan": "રીંગણ",
    "olo": "ઓળો",
    "muthiya": "મુઠિયા",
    "kachori": "કચોરી",
    "khandvi": "ખાંડવી",
    "dabeli": "દાબેલી",
    "puran": "પૂરણ",
    "poli": "પોળી",
    "vedmi": "વેડમી",
    "shrikhand": "શ્રીખંડ",
    "basundi": "બાસુંદી",
    "mohanthal": "મોહનથાળ",
    "sukhdi": "સુખડી",
    "khichu": "ખીચું",
    "sev": "સેવ",
    "tameta": "ટામેટા",
    "tameta nu": "ટામેટાનું",
    "batata": "બટાકા",
    "bataka": "બટાકા",
    "poha": "પૌંઆ",
    "pauva": "પૌંઆ",
    "rotli": "રોટલી",
    "bhakhri": "ભાખરી",
    "rotlo": "રોટલો",

    # Ingredients & Kitchen Terms
    "besan": "બેસન",
    "chana": "ચણા",
    "tel": "તેલ",
    "singtel": "સીંગતેલ",
    "ghee": "ઘી",
    "marche": "મરચું",
    "marchu": "મરચું",
    "lilu": "લીલું",
    "lasan": "લસણ",
    "dungri": "ડુંગળી",
    "kothmir": "કોથમીર",
    "haldi": "હળદર",
    "hing": "હિંગ",
    "gor": "ગોળ",
    "khatu": "ખાટું",
    "mithu": "મીઠું",
    "dahi": "દહીં",
    "chhodo": "છોડો",
    "jain": "જૈન",
    "shakahari": "શાકાહારી",
    "rasoi": "રસોઈ",
    "swadist": "સ્વાદિષ્ટ",
    "ghar": "ઘર",
    "savare": "સવારે",
    "nasto": "નાસ્તો",
    "bapor": "બપોર",
    "saanje": "સાંજે"
}

# Key phonetics for character conversion
CHAR_MAP = {
    "kh": "ખ", "gh": "ઘ", "ch": "ચ", "chh": "છ", "jh": "ઝ",
    "th": "થ", "dh": "ધ", "ph": "ફ", "bh": "ભ", "sh": "શ",
    "k": "ક", "g": "ગ", "j": "જ", "t": "ત", "d": "દ", "n": "ન",
    "p": "પ", "b": "બ", "m": "મ", "y": "ય", "r": "ર", "l": "લ",
    "v": "વ", "w": "વ", "s": "સ", "h": "હ"
}

def is_romanized_gujarati(text: str) -> bool:
    """Check if query is written in Romanized Gujarati (Gujlish)."""
    words = re.findall(r'[a-zA-Z]+', text.lower())
    if not words:
        return False
    match_count = sum(1 for w in words if w in GUJLISH_WORD_MAP)
    return (match_count / max(len(words), 1)) >= 0.25 or any(w in [
        "kem", "banavvo", "banavvi", "banavani", "rit", "joiye", "chhe", "rasoi", "undhiyu", "locho"
    ] for w in words)

def transliterate_gujlish_to_gujarati(text: str) -> Tuple[bool, Optional[str]]:
    """
    Translates Romanized Gujarati text to Gujarati Unicode.
    Example: 'Locho kem banavvo?' -> (True, 'લોચો કેમ બનાવવો?')
    """
    clean_text = text.strip()
    words = clean_text.split()
    converted_words = []
    has_match = False

    for word in words:
        # Strip trailing punctuation
        match = re.match(r"^([a-zA-Z]+)([\?\.\,\!\:\;]*)$", word)
        if match:
            core = match.group(1).lower()
            punct = match.group(2)
            if core in GUJLISH_WORD_MAP:
                converted_words.append(GUJLISH_WORD_MAP[core] + punct)
                has_match = True
            else:
                converted_words.append(word)
        else:
            converted_words.append(word)

    if has_match:
        return True, " ".join(converted_words)
    return False, None
