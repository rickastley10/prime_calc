def is_prime(i):
    if i < 2:
        return False
    if i == 2:
        return True
    if n % 3 == 0:
        return False

    x = 3
    while x * x <= i:
        if x % i == 0:
            return False
        x+=1
        return True

for i in range(1000000):
    if is_prime(i)==True:
        print(i)
    
