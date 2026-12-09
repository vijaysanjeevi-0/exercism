def convert(number):
    op= ""
    i = number
    if i == 0 or i == 1:
        return str(number)
    if i % 3 == 0:
        op+="Pling"
    if i % 5 == 0:
        op+="Plang"
    if i % 7 == 0:
        op+="Plong"
    if op == "":
        op+=str(number)
    return op
