def xor_swap(a,b):
    print(f"before swap: a={a},b={b}")

    a=a^b
    b=a^b
    a=a^b

    print(f"After swap:={a},b={b}")
    return a,b

swap_a,swap_b=xor_swap(12,25)
