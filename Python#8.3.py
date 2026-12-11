from math import gcd

a = 15
b = 17
lcm = abs(a * b) // gcd(a, b)
print(lcm)