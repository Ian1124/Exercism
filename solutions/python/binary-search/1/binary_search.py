def find(search_list, value):
    left = 0
    right = len(search_list)
    while left < right :
        middle = (left + right)//2
        if search_list[middle] == value:
            return middle
        if search_list[middle] < value:
            left = middle + 1
        else :
            right = middle
    raise ValueError("value not in array")
    
    
    
