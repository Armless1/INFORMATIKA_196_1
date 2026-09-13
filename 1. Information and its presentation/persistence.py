def persistence(num):
    n=0
    while num>=10:
        str_num=str(num)
        k=1
        for i in str_num:
           k*=int(i)
        num=k
        n+=1
    return n
if __name__ == '__main__':
    print(persistence(39))
    print(persistence(999))
    print(persistence(25))
    print(persistence(4))
    for i in range(1000000):
        if persistence(i) == 5:
            print(f"Число с устойчивостью 5 найдено: {i}")
            break