p = 5000
r = 5
t = 2

amount = p * (1 + r / 100) ** t
ci = amount - p

print("Compound Interest =", ci)
