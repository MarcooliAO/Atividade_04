n = int(input())

while n < 1 or n > 100:
    n = int(input())

for i in range (n):
    x = int(input())
    while x < 1 or x > 10**7:
        x = int(input())
    
    val_min = 2
    primo = True

    if x <= 1:
        primo = False
    else:
        while val_min < x:
            if x % val_min == 0:
                primo = False
                break
            val_min = val_min + 1

    if primo:
        print(f"{x} é primo")
    else:
        print(f"{x} não é primo")