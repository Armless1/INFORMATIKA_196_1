def century_message(name, age, current_year):
    current_year-=age
    current_year+=100
    return f"'{name}, тебе исполнится 100 лет в {current_year} году'"
current_year=2025
if __name__ == "__main__":
    name=str(input('Имя: '))
    age=int(input('Ваш возраст: '))
    print(century_message(name, age, current_year))