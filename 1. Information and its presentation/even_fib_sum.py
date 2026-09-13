def even_fib_sum(limit):
    f1=1
    f2=2
    sum=0
    while f1<=limit:
        if f1%2==0:
            sum+=f1
        o_f1=f1
        f1=f2
        f2=o_f1+f2
    return sum
if __name__ == '__main__':
    print(even_fib_sum(13))
    print(even_fib_sum(34))
    print(even_fib_sum(100))
    print(even_fib_sum(200))
    print(even_fib_sum(10000))
    print(even_fib_sum(4000000))