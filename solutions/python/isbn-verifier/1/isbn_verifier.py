def is_valid(isbn):
    val = 0
    isbn = isbn.replace('-','')
    
    if isbn[0:-1].isdigit() and len(isbn) == 10 and (isbn[-1] == 'X' or isbn[-1].isdigit()):
        for i,v in enumerate(isbn):
            if v == 'X':
                v= 10
            val+=int(v) * (10-i)
        val %= 11
        return val == 0
    return False