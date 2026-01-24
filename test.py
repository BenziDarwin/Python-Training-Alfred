def dig_pow(n, p):
    return sum(list(map(lambda t: int(t[1]) ** (p + t[0]), enumerate(str(n))))) // n

print(dig_pow(89,1))