def find_anagrams(word, candidates):
    result = []
    left = word.lower()
    for item in candidates:
        right = item.lower()
        if left == right:
            continue
        if sorted(left) == sorted(right):
            result.append(item)
    return result
