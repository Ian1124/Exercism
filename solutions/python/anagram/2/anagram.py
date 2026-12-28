def find_anagrams(word, candidates):
    result = []
    sorted_left = sorted(word.lower())
    for item in candidates:
        right = item.lower()
        if word.lower() != right and sorted_left == sorted(right):
            result.append(item)
    return result
