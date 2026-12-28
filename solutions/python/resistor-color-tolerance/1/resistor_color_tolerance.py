def label_decoder(colors):
    value = 0
    if colors == ['black']:
        return '0 ohms'
    for color in colors[:-2]:
        value = value * 10 + colors_table.index(color)
    value = value * 10 ** colors_table.index(colors[-2])
    result = '0 ohms'
    for divisor, unit in ((1000000000, 'gigaohms'), (1000000, 'megaohms'), (1000, 'kiloohms'), (1, 'ohms')):
        if value >= divisor:
            result =f"{value / divisor:g} {unit}"
            break
    tolerance = tolerance_table[colors[-1]]
    return f"{result} {tolerance}"
    
colors_table = [
        'black', 'brown', 'red', 'orange', 'yellow', 
        'green', 'blue', 'violet', 'grey', 'white',
    ]
tolerance_table = {'grey':'±0.05%', 'violet':'±0.1%', 'blue':'±0.25%', 'green':'±0.5%',
                  'brown':'±1%', 'red':'±2%', 'gold':'±5%', 'silver':'±10%'}