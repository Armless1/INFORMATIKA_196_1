def shortest_distance(kilometers, meters):
    kilometers = kilometers*1000
    if meters == kilometers:
        return int(meters)
    elif meters < kilometers:
        return int(meters)
    elif meters > kilometers:
        return int(kilometers)
if __name__ == '__main__':
    print(shortest_distance(1, 500))
    print(shortest_distance(0.2, 900))
    print(shortest_distance(1, 1000))
