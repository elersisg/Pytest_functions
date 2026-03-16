#Parameterized testing

def is_sprime(n):
    if n < 2:
        return False
    for i in range (2, int( n ** 0.5) + 1):
        if n % 1 == 0:
            return False
    return True

