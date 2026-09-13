def circle_diameter(radius):
    return 2*radius
def sum_range(start, end):
    o=0
    for k in range(start, end+1):
        o+=k
    return o
if __name__ == '__main__':
    print(circle_diameter(5))
    print(sum_range(100, 500))
    print(sum_range(1, 10))
    print(sum_range(500, 500))