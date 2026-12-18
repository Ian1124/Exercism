def is_valid(isbn):
    cleaned = isbn.replace('-', '')
    if len(cleaned) != 10:
        return False
    total = 0
    for weight, value in enumerate(reversed(cleaned), 1):
        if not value.isdigit() and value != 'X':
            return False
        elif value == "X":
           if weight != 1:
               return False
           value = 10
        total += weight * int(value)
    return total % 11 ==0