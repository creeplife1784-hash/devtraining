class Car:
    def __init__(self, brand, model, year, repair_cost):
        self.brand = brand
        self.model = model
        self.year = year
        self.repair_cost = repair_cost
cars = [
    Car("BMW", "M5", 2024, 150000),
    Car("Mercedes", "C63", 2011, 100000),
    Car("Audi", "R8 Turbo", 2005, 50000),
    Car("Lada", "Granta", 2011, 10000)
]

def add_car():
    print("-------Добавление нового авто-------")
    try:
        brand = input("Введите название марки авто: ")
        model = input("Введите название модели авто: ")
        if not brand.strip() or not model.strip():
            print("Марка и модель не могут быть пустыми")
            return
        year = int(input("Введите год выпуска авто: "))
        if year < 1886 or year > 2026:
            print("Некорректный год")
            return
        repair_cost = int(input("Введите цену за ремонт авто: "))
        if repair_cost < 0:
            print("Стоимость не может быть отрицательной")
            return
        car = Car(brand, model, year, repair_cost)
        cars.append(car)
        print("Новое авто добавлено")
    except ValueError:
        print("Введено некорректное значение")

def show_cars():
    if not cars:
        print("Список пуст")
        return
    print("-------Список всех авто-------")
    for car in cars:
        print(car.brand, car.model, "|", car.year, "|", car.repair_cost)


def search_brand():
    print("-------Поиск по марке-------")
    brand = input("Введите название марки: ")
    found = False
    for car in cars:
        if car.brand.lower() == brand.lower():
            print(f"Был найден автомобиль - {car.brand} {car.model}")
            found = True
    if not found:
        print("Авто не был найден")

def edit_repair_cost():
    print("-------Редактирование цены ремонта-------")
    brand = input("Введите название марки: ")
    model =  input("Введите название модели: ")
    for car in cars:
        if car.brand.lower() == brand.lower() and car.model.lower() == model.lower():
            try:
                new_price = int(input(f"Авто {brand} {model} найден - введите новую стоимость ремонта: "))
                if new_price < 0:
                    print("Цена не может быть отрицательной")
                    return
                car.repair_cost = new_price
                print("Стоимость ремонта изменена")
                return
            except ValueError:
                print("Введите корректное значение")
                return

    print("Данный авто не найден")

def delete_car():
    print("-------Удаление авто из списка-------")
    brand = input("Введите название марки: ")
    model =  input("Введите название модели: ")
    for car in cars:
        if car.brand.lower() == brand.lower() and car.model.lower() == model.lower():
            cars.remove(car)
            print("Автомобиль успешно удалён")
            return
    print("Данный авто не найден")

def statistics():
    print("-------Просмотр статистики-------")
    if not cars:
        print("Список пуст")
        return
    total = 0
    for car in cars:
        total += car.repair_cost
    print(f"Общее кол-во автомобилей: {len(cars)}\nОбщая стоимость ремонта всех автомобилей: {total}\nСредняя стоимость ремонта всех автомобилей: {total / len(cars)}")

while True:
    print("\n===== АВТОСЕРВИС =====")
    print("1. Добавить автомобиль")
    print("2. Показать все автомобили")
    print("3. Найти автомобиль")
    print("4. Изменить стоимость ремонта")
    print("5. Удалить автомобиль")
    print("6. Статистика")
    print("0. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        add_car()
    elif choice == "2":
        show_cars()
    elif choice == "3":
        search_brand()
    elif choice == "4":
        edit_repair_cost()
    elif choice == "5":
        delete_car()
    elif choice == "6":
        statistics()
    elif choice == "0":
        print("Выход из программы")
        break
    else:
        print("Неверный пункт меню")



