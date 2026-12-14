def line_up(name, number):
    number = str(number)
    print(number)
    if number[-2:] in ('11', '12', '13'):
        number += 'th'
    elif number[-1] == '1':
        number += 'st'
    elif number[-1] == '2':
        number += 'nd'
    elif number[-1] == '3':
        number += 'rd'
    else:
        number += 'th'
    return f'{name}, you are the {number} customer we serve today. Thank you!'
