products = [
    {"name": "Ноутбук", "price": 50000},
    {"name": "Телефон", "price": 30000},
    {"name": "Монитор", "price": 15000}
]

def search_product():
    name = input("Введите название товара: ")
    found = False
    for product in products:
        if product["name"] == name:
            print(f"Название: {name}, Цена: {product['price']}")
        found = True
    if not found:
        print("Товар не найден")

def statistics():
    total_price = 0

    for product in products:
        total_price += product["price"]

    print(f"Общая стоимость товаров: {total_price}\nОбщее кол-во товаров:", len(products))

statistics()
search_product()