class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

products = [
    Product("Клавиатура", 15000),
    Product("Монитор", 20000)
]
def show_info():
    for product in products:
        print(f"{product.name} - {product.price}")

def search_product():
    name = input("Введите название товара: ")
    for product in products:
        if product.name.lower() == name.lower():
            print(f"Товар '{product.name}' найден, его цена - {product.price}")
            return
    print("Товар не найден")

def edit_price():
    name = input("Введите название товара: ")
    for product in products:
        if product.name.lower() == name.lower():
            new_price = input(f"Товар '{product.name}' найден, его нынешняя цена - {product.price}, введите новую цену: ")
            product.price = new_price
            print("Цена обновлена")
            return
    print("Товар не найден")

def discount():
    name = input("Введите название товара: ")
    for product in products:
        if product.name.lower() == name.lower():
            percent = int(input(f"Товар '{product.name}' найден, его нынешняя цена - {product.price}, введите скидку на него: "))
            if 0 < percent <= 100:
                product.price = product.price * (1 - int(percent) / 100)
            else:
                print("Скидка должна быть от 0 до 100")
            return
    print("Товар не найден")
    return

product1 = Product("Клавиатура", 15000)
product2 = Product("Монитор", 20000)

discount()
show_info()
