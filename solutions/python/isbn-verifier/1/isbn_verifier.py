def is_valid(isbn):
    clened = isbn.replace('-', '')
    if len(clened) != 10:
        return False
    total = 0
    isbn_reversed = clened[::-1]
    for i in range(10):
        if i == 0 and isbn_reversed[i] == 'X':
            total += 10 * (i+1)
            continue
        elif isbn_reversed[i].isdigit():
            total += (i+1) * int(isbn_reversed[i])
        else:
            return False
    return total % 11 == 0