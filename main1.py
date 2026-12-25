products = []

def add_product():
    name = input("Введите название товара: ")
    products.append(name)
    print("Товар добавлен")
def show_products():
    if not products:
        print("Список пуст")
    else:
        for product in products:
            print(product)
def search_product():
    name = input("Введите название товара: ")
    if name in products:
        print("Товар найден")
    else:
        print("Товар не найден")
def edit_product():
    old_name = input("Введите название товара: ")
    if old_name in products:
        new_name = input("Введите название нового товара: ")
        index = products.index(old_name)
        products[index] = new_name
        print("Товар успешно изменён")
    else:
        print("Товар не найден")
def delete_product():
    name = input("Введите название товара: ")
    if name in products:
        products.remove(name)
        print("Товар удалён")
    else:
        print("Товар не найден")
def statistics():
    print("Всего товара:", len(products))

while True:
    print("1. Добавить")
    print("2. Просмотреть")
    print("3. Найти")
    print("4. Изменить")
    print("5. Удалить")
    print("6. Статистика")
    print("0. Выход")

    choice = input("Выберите дейтсвие: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        show_products()
    elif choice == "3":
        search_product()
    elif choice == "4":
        edit_product()
    elif choice == "5":
        delete_product()
    elif choice == "6":
        statistics()
    elif choice == "0":
        break
    else:
        print("Выберите пункт из доступных")