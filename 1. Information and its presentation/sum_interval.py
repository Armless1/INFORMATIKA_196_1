def sum_interval(a, b):
    n = abs( b - a ) + 1
    return (a+b) * n // 2
if __name__ == '__main__':
    print(sum_interval(1, 0))
    print(sum_interval(1, 2))
    print(sum_interval(-1, 2))
    print(sum_interval(5, 5))
