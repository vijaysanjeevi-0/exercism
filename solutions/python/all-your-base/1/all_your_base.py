def rebase(input_base, digits, output_base):
    if not (input_base >= 2) :
        raise ValueError("input base must be >= 2")
    if not (output_base >= 2) :
        raise ValueError("output base must be >= 2")
    if digits == [] or sum(digits) == 0:
        return [0]
    for d in digits:
        if not (0 <= d < input_base):
            raise ValueError("all digits must satisfy 0 <= d < input base")
    decode = 0
    for i,n in enumerate(reversed(digits)):
        decode += n * (input_base ** i)
    op = []
    while decode > 0:
        op.insert(0,decode % output_base) 
        decode //= output_base
    return op