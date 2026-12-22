units = ('ohms', 'kiloohms', 'megaohms', 'gigaohms')
def label(colors):
    value = (colors_table().index(colors[0]) * 10 + colors_table().index(colors[1])) * 10 ** colors_table().index(colors[2])
    for divisor, unit in ((1000000000, 'gigaohms'), (1000000, 'megaohms'), (1000, 'kiloohms'), (1, 'ohms')):
        if value >= divisor:
            return f"{value // divisor} {unit}"
    return '0 ohms'
def colors_table():
    return [
        'black', 'brown', 'red', 'orange', 'yellow', 
        'green', 'blue', 'violet', 'grey', 'white',
    ]