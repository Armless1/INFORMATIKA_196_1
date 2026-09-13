def greet(username):
    return f'Hello, {username}'
if __name__ == "__main__":
    username=str(input('Введите имя: '))
    print(greet(username))