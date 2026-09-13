def month_calendar(start_weekday, days):
    res = ""
    res += "   " * start_weekday
    col = start_weekday

    for day in range(1, days + 1):
        res += f"{day:2}"
        col += 1

        if col == 7:
            res = res.rstrip() + "\n"
            col = 0
        else:
            res += " "

    return res.rstrip()

if __name__ == "__main__":
    print(month_calendar(6, 31))