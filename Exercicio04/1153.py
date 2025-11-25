n = int(input())

while n < 0 or n > 13:
    n = int(input())

resultado = 1

while n > 1:
    resultado = resultado * n
    n -= 1

print(resultado)