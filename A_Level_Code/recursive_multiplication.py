def mult(a, b):
    if b == 0:
        return 0
    return a + mult(a,b-1)

print(mult(6, 4))
print(mult(6,3))
print(mult(6,2))
print(mult(6,1))
print(mult(6,0))