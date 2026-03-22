import re

# a) Number Normalization
# Dictionary for simple conversions
HINDI_NUMBERS = {
    'शून्य': 0, 'एक': 1, 'दो': 2, 'तीन': 3, 'चार': 4, 'पांच': 5, 'पाँच': 5, 
    'छह': 6, 'सात': 7, 'आठ': 8, 'नौ': 9, 'दस': 10, 'ग्यारह': 11, 'बारह': 12, 
    'तेरह': 13, 'चौदह': 14, 'पंद्रह': 15, 'सोलह': 16, 'सत्रह': 17, 'अठारह': 18, 
    'उन्नीस': 19, 'बीस': 20, 'इक्कीस': 21, 'बाईस': 22, 'तेईस': 23, 'चौबीस': 24, 
    'पच्चीस': 25, 'छब्बीस': 26, 'सत्ताईस': 27, 'अट्ठाईस': 28, 'उनतीस': 29, 
    'तीस': 30, 'इकतीस': 31, 'बत्तीस': 32, 'तैंतीस': 33, 'चौंतीस': 34, 
    'पैंतीस': 35, 'छत्तीस': 36, 'सैंतीस': 37, 'अड़तीस': 38, 'उनतालीस': 39, 
    'चालीस': 40, 'इकतालीस': 41, 'बयालीस': 42, 'तैंतालीस': 43, 'चौवालीस': 44, 
    'पैंतालीस': 45, 'छियालीस': 46, 'सैंतालीस': 47, 'अड़तालीस': 48, 'उनचास': 49, 
    'पचास': 50, 'इक्यावन': 51, 'बावन': 52, 'तिरेपन': 53, 'चौवन': 54, 
    'पचपन': 55, 'छप्पन': 56, 'सत्तावन': 57, 'अट्ठावन': 58, 'उनसठ': 59, 
    'साठ': 60, 'इकसठ': 61, 'बासठ': 62, 'तिरसठ': 63, 'चौंसठ': 64, 
    'पैंसठ': 65, 'छियासठ': 66, 'सड़सठ': 67, 'अड़सठ': 68, 'उनहत्तर': 69, 
    'सत्तर': 70, 'इकहत्तर': 71, 'बहत्तर': 72, 'तिहत्तर': 73, 'चौहत्तर': 74, 
    'पचहत्तर': 75, 'छिहत्तर': 76, 'सतहत्तर': 77, 'अठहत्तर': 78, 'उन्नासी': 79, 
    'अस्सी': 80, 'इक्यासी': 81, 'बयासी': 82, 'तिरासी': 83, 'चौरासी': 84, 
    'पचासी': 85, 'छियासी': 86, 'सत्तासी': 87, 'अट्ठासी': 88, 'नवासी': 89, 
    'नब्बे': 90, 'इक्यानवे': 91, 'बानवे': 92, 'तिरानवे': 93, 'चौरानवे': 94, 
    'पचानवे': 95, 'छियानवे': 96, 'संतानवे': 97, 'अट्ठानवे': 98, 'निन्यानवे': 99,
    'सौ': 100, 'हज़ार': 1000, 'हजार': 1000, 'लाख': 100000, 'करोड़': 10000000
}

# Idioms/edge cases that shouldn't be converted
IDIOMS = [
    "दो-चार", "नौ दो ग्यारह", "एक ना एक", "सौ बात की एक बात", 
    "बीसों बार", "चार दिन की चांदनी"
]

def normalize_numbers(text):
    # Protect idioms by temporarily replacing them with a placeholder
    protected = {}
    for i, idiom in enumerate(IDIOMS):
        if idiom in text:
            placeholder = f"__IDIOM_{i}__"
            protected[placeholder] = idiom
            text = text.replace(idiom, placeholder)
            
    words = text.split()
    result = []
    
    i = 0
    while i < len(words):
        word = words[i]
        
        # Compound number check (e.g., तीन सौ चौवन)
        if i + 2 < len(words) and word in HINDI_NUMBERS and words[i+1] in ['सौ', 'हज़ार', 'हजार', 'लाख'] and words[i+2] in HINDI_NUMBERS:
            multiplier = HINDI_NUMBERS[words[i+1]]
            val = (HINDI_NUMBERS[word] * multiplier) + HINDI_NUMBERS[words[i+2]]
            result.append(str(val))
            i += 3
            continue
            
        # Partial compound (e.g. तीन सौ)
        if i + 1 < len(words) and word in HINDI_NUMBERS and words[i+1] in ['सौ', 'हज़ार', 'हजार', 'लाख']:
            multiplier = HINDI_NUMBERS[words[i+1]]
            val = HINDI_NUMBERS[word] * multiplier
            result.append(str(val))
            i += 2
            continue
            
        # Check simple single number
        if word in HINDI_NUMBERS:
            result.append(str(HINDI_NUMBERS[word]))
            i += 1
            continue
            
        result.append(word)
        i += 1
        
    final_text = " ".join(result)
    
    # Restore idioms
    for placeholder, idiom in protected.items():
        final_text = final_text.replace(placeholder, idiom)
        
    return final_text


# b) English Word Detection
# A simplified heuristic to detect English words in Devanagari.
# Real world: Compare against a dictionary of valid Hindi words or 
# check for common English transliteration suffixes (e.g. 'िंग' for -ing)
# For this demo, we use a predefined list of English words usually written in Devanagari.
COMMON_ENG_IN_HINDI = {"कंप्यूटर", "इंटरव्यू", "प्रॉब्लम", "सॉल्व", "जॉब", "टाइम", "ऑफिस"}

def detect_english_words(text):
    words = text.split()
    tagged_words = []
    for w in words:
        clean_w = w.strip('.,!?()[]{"\'}।')
        if clean_w in COMMON_ENG_IN_HINDI:
            tagged = w.replace(clean_w, f"[EN]{clean_w}[/EN]")
            tagged_words.append(tagged)
        else:
            tagged_words.append(w)
    return " ".join(tagged_words)


def pipeline(text):
    text = normalize_numbers(text)
    text = detect_english_words(text)
    return text

if __name__ == "__main__":
    print("--- Number Normalization Tests ---")
    tests = [
        "मेरे पास दो किताबें हैं",
        "उसने तीन सौ चौवन रुपये दिए",
        "मुझे दो-चार बातें करनी हैं" # Idiom edge case
    ]
    for t in tests:
        print(f"Input:  {t}")
        print(f"Output: {pipeline(t)}\n")

    print("--- English Detection Tests ---")
    tests = [
        "मेरा इंटरव्यू बहुत अच्छा गया और मुझे जॉब मिल गई",
        "ये प्रॉब्लम सॉल्व नहीं हो रहा"
    ]
    for t in tests:
        print(f"Input:  {t}")
        print(f"Output: {pipeline(t)}\n")
