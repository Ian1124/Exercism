def is_paired(input_string):
    PAIRS = {')':'(',
             '}':'{',
             ']':'['}
    KEY_WORD = set(PAIRS.values())
    stack = []
    for char in input_string:
        if char in KEY_WORD:
            stack.append(char)
        elif char in PAIRS:
            if not stack or PAIRS[char] != stack.pop():
                return False
    return not stack
