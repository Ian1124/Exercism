def is_isogram(phrase):
    char_set = set()
    lowered = phrase.lower()
    for char in lowered:
        if not char.isalpha():
            continue
        if char in char_set:
            return False
        char_set.add(char)
    return True
