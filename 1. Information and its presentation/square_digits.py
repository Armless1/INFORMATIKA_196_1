def square_digits(n):
    f=''
    n=str(n)
    for c in n:
        c=int(c)
        c=c**2
        f+=str(c)
    return int(f)
if __name__ == '__main__':
    print(square_digits(3212))
    print(square_digits(2112))
    print(square_digits(0))
    print(square_digits(999))
    print(square_digits(10001))
