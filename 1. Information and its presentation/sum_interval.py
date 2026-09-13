def sum_interval(a, b):
    f=0
    if a==b:
        return a
    else:
        for i in range(a,b+1):
            f += i

    return f
if __name__ == '__main__':
    print(sum_interval(5, 5))
