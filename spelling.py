from spellchecker import SpellChecker


def correct_spelling(query_terms):
    spell = SpellChecker()
    corrected = []
    has_changes = False

    for term in query_terms:
        if term.upper() in ["AND", "OR", "NOT"]:
            corrected.append(term)
            continue

        correction = spell.correction(term)
        if correction and correction != term:
            corrected.append(correction)
            has_changes = True
        else:
            corrected.append(term)

    if has_changes:
        return " ".join(corrected)
    else:
        return None
