def is_disarium(n):
    k=0
    f=0
    n=str(n)
    for c in n:
        k+=1
        c=int(c)
        c=c**k
        f+=c
    return f
if __name__=='__main__':
    print(is_disarium(89))
    print(is_disarium(135))
    print(is_disarium(564))