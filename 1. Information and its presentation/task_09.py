def max_of_three(a, b, c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    elif c>b and c>a:
        return c
    elif a==b==c:
        return a
if __name__ == "__main__":
    a=int(input("Введите число a: "))
    b=int(input("Введите число b: "))
    c=int(input("Введите число c: "))
    print(max_of_three(a, b, c))
