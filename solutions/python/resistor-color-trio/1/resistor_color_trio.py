def label(colors):
    if colors_table().index(colors[2]) >= 9:
        return f"{(colors_table().index(colors[0]) * 10 + colors_table().index(colors[1])) * 10 ** colors_table().index(colors[2]) // 1000000000} gigaohms"
    elif colors_table().index(colors[2]) >= 6:
        return f"{(colors_table().index(colors[0]) * 10 + colors_table().index(colors[1])) * 10 ** colors_table().index(colors[2]) // 1000000} megaohms"
    elif colors_table().index(colors[2]) >= 2:
        return f"{(colors_table().index(colors[0]) * 10 + colors_table().index(colors[1])) * 10 ** colors_table().index(colors[2]) // 1000} kiloohms"
    return f"{(colors_table().index(colors[0]) * 10 + colors_table().index(colors[1])) * 10 ** colors_table().index(colors[2])} ohms"
def colors_table():
    return [
        'black', 'brown', 'red', 'orange', 'yellow', 
        'green', 'blue', 'violet', 'grey', 'white',
    ]