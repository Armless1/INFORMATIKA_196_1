def team_weights(weights):
    team1 = 0
    team2 = 0
    for i in range(len(weights)):
        if i % 2 == 0:
            team1 += weights[i]
        else:
            team2 += weights[i]

    return (team1, team2)

if __name__ == '__main__':
    print(team_weights([13, 27, 49]))
    print(team_weights([50, 60, 70, 80]))
    print(team_weights([]))