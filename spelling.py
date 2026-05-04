from spellchecker import SpellChecker

def correct_spelling(query_terms):
    spell = SpellChecker()
    corrected = []
    has_changes = False
    
    for term in query_terms:
        # Ignore Boolean operators
        if term.upper() in ["AND", "OR", "NOT"]:
            corrected.append(term)
            continue
            
        correction = spell.correction(term)
        if correction and correction != term:
            corrected.append(correction)
            has_changes = True
        else:
            corrected.append(term)
            
    return " ".join(corrected) if has_changes else None
