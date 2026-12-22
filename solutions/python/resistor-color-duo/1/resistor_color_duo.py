def value(colors):
    return colors_table().index(colors[0]) * 10 + colors_table().index(colors[1])
def colors_table():
    return [
        'black', 'brown', 'red', 'orange', 'yellow',
        'green', 'blue', 'violet', 'grey', 'white',
    ]