def compare(m, n):
    if m>n:
        return "Number m > n"
    elif n>m:
        return "Number m < n"
    elif n==m:
        return "The numbers are equal"
if __name__ == "__main__":
    m=int(input('Введи m: '))
    n=int(input('Введи n: '))
    print(compare(m, n))

