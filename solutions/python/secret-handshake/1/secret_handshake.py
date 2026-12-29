def commands(binary_str):
    secret = ('wink',
              'double blink',
              'close your eyes',
              'jump')
    reversed_str = binary_str[-1:0:-1]
    result = [action for i, action in enumerate(secret) if int(reversed_str[i])]
    if binary_str[0] == '1':
        return result[::-1]
    return result
