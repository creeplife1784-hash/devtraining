class Book:
    def __init__(self, name, author, year, price):
        self.name = name
        self.author = author
        self.year = year
        self.price = price
books = [
    Book("Война и мир", "Лев Николаевич", 1867, 400)
]

def empty_lab():
    if not books:
        print("Библиотека пуста")
        return

def search():
    print("-------Поиск книг по названию-------")
    empty_lab()
    name = input("Введите название книги: ")
    for book in books:
        if book.name == name:
            print("Книга успешно найдена")
            print(f"Название: {book.name}\n"
                  f"Автор: {book.author}\n"
                  f"Год издания: {book.year}\n"
                  f"Цена: {book.price}")
            return
    print("Книга не найдена")

def add():
    print("-------Добавление книг-------")
    empty_lab()
    try:
        name = input("Введите название новой книги: ")
        autor = input("Введите имя автора: ")
        year = int(input("Введите год издания: "))
        if year < 1678 or year > 2026:
            print("Введите корректное значение!")
            return
        price = int(input("Введите цену на книгу: "))
        if price < 0:
            print("Введите корректное значение!")
            return
        book = Book(name, autor, year, price)
        for book in books:
            if book.name == name and book.author == autor and book.year == year:
                print("Данная книга уже существует в библиотеке")
                return
        books.append(book)
        print("Книга успешно добавлена")
    except ValueError:
        print("Введено некорректное значение")
        return

def delete():
    print("-------Добавление книг-------")
    empty_lab()
    name = input("Введите название книги для удаления: ")
    autor = input("Введите имя автора для уточнения: ")
    for book in books:
        if book.name == name and book.author == autor:
            books.remove(book)
            print("Книга успешно удалена")
            return
    print("Данная книга отсутсвует в библиотеке")

def show():
    print("-------Список всех имеющихся книг-------")
    empty_lab()
    for book in books:
        print(f"Название: {book.name} Автор: {book.author} Год издания: {book.year} Цена: {book.price}")


while True:
    print("--------Библиотека--------\n"
          "1.Добавление книги\n"
          "2.Поиск книги\n"
          "3.Удаление книги\n"
          "4.Список всех книг\n"
          "5.\n"
          "6.\n"
          "0.Выход\n")
    choice = input("Введите пункт: ")
    if choice == "1":
        add()
    elif choice == "2":
        search()
    elif choice == "3":
        delete()
    elif choice == "4":
        show()
    elif choice == "0":
        print("Досвидание 👋")
        break