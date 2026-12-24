import ast

products = [
    { 
        "name": "iPhone 15",
        "price": 32000,
        "quantity": 7,
        "category": "Смартфон"
    },
    {
        "name": "Samsung S24",
        "price": 28500,
        "quantity": 4,
        "category": "Смартфон"
    },
    {
        "name": "MacBook Air",
        "price": 45000,
        "quantity": 3,
        "category": "Ноутбук"
    },
    {
        "name": "ASUS TUF",
        "price": 52000,
        "quantity": 2,
        "category": "Ноутбук"
    },
    {
        "name": "Logitech G502",
        "price": 2400,
        "quantity": 12,
        "category": "Мышь"
    }, 
    { 
        "name": "Razer BlackWidow",
        "price": 6500,
        "quantity": 5,
        "category": "Клавиатура"
    }, 
    {
        "name": "Sony WH-1000XM5",
        "price": 12500,
        "quantity": 6,
        "category": "Наушники"
    },
    {
        "name": "AirPods Pro 2",
        "price": 8500,
        "quantity": 9,
        "category": "Наушники"
    }
]

def save_products(products):
    file = open("products.txt", 'w')
    file.write(str(products))
    file.close()

def load_products():
    try:
        file = open("products.txt", "r")
        data = file.read()
        file.close()

        loaded_products = ast.literal_eval(data)
        return loaded_products

    except FileNotFoundError:
        return products


def sort_by_price(products):
    sorted_products = sorted(products, key=lambda product: product['price'])

    for product in sorted_products:
        print(f"{product['name']} — {product['price']}")
    
    min_price = min(products, key=lambda product: product['price'])
    max_price = max(products, key=lambda product: product['price'])

    print(f"Самый дешёвый товар: {min_price['name']}")
    print(f"Цена: {min_price['price']}")
    print(f"Количество: {min_price['quantity']}")
    print(f"Категория: {min_price['category']}")
    
    print(f"Самый дорогой товар: {max_price['name']}")
    print(f"Цена: {max_price['price']}")
    print(f"Количество: {max_price['quantity']}")
    print(f"Категория: {max_price['category']}")

def count_products(products):
    count_name = 0
    count_quantity = 0
    
    for product in products:
        count_name += 1
    print("Разнообразие товаров на складе: ",count_name )

    for product in products:
        count_quantity += product['quantity']
    print("Общее количетво единиц товаров на складе: ", count_quantity)

def calculate_inventory_value(products):
    total = 0

    for product in products:
        total_price = product['price'] * product['quantity']
        total += total_price

    print(f"Общая стоимость склада: {total}")


def show_category(products):
    found = False
    name = input("Введите категорию для поиска: ")

    for product in products:
        if product['category'] == name:
            found = True
            print(product['name'])

    if found == False:
        print("Товары указанной категории не найдены")
        return

def add_product(products):
    name = input("Введите название товара: ")
    price = int(input("Введите стоимость товара: "))
    quantity = int(input("Введите количество: "))
    category = input("Категория: ")

    new_product = {
        "name": name,
        "price": price,
        "quantity": quantity,
        "category": category
    }

    products.append(new_product)

    save_products(products)

    print("Продукт добавлен!")

def show_products(products):
    for product in products:
        print(f"Название: {product['name']}, Цена: {product['price']}, Остаток: {product['quantity']}, Категория: {product['category']} ")

def find_product(products):
    name = input("Введите название")
    found = False

    for product in products:
        if name == product['name']:
            found = True 
            print(f"Название: {product['name']}, Цена: {product['price']}, Остаток: {product['quantity']}, Категория: {product['category']}")

    if found == False:
        print("Товар не найден")
        return 

def update_quantity(products):
    found = False
    name = input("Введите название товара: ")
    action = int(input("Введите количество: "))

    for product in products:
        if product['name'] == name:
            product["quantity"] = action
            found = True
            save_products(products)
            print(f"Продукт: {product['name']}, Количество изменено на {action}. Текущее количество: {product['quantity']}")

    if found == False:
        print("Товар не найден")
        return

def remove_stock(products):
    
    name = input("Введите название товара: ")
    amount = int(input("Введите количество"))
    found = False
    for product in products:
        if product['name'] == name:
            if amount > 0:
                if amount <= product['quantity']:
                    product['quantity'] -= amount
                    found = True
                    save_products(products)
                    print("Товар успешно удален")
                    print(f"Актуальный остаток товара {product['name']} - {product['quantity']}")
                else:
                    print("Недостаточно товара на складе")
                    return
            else:
                print("Некорретный ввод")
                return
    
    if found == False:
        print("Товар не найден")
        return


products = load_products()

if __name__ == "__main__":
    while True:
        print("STOCKMASTER")
        print("1: Показать все товары")
        print("2: Добавить товар")
        print("3: Найти товар")
        print("4: Изменить количество")
        print("5: Списать товар")
        print("6: Поиск по категории")
        print("7: Посчитать общую стоимость")
        print("8: Посчитать количество товара на складе")
        print("9: Сортировка списка")
        print("0: Выход")

        menu = input()
        if menu == "1":
            show_products(products)
        elif menu == "2":
            add_product(products)
        elif menu == "3":
            find_product(products)
        elif menu == "4":
            update_quantity(products)
        elif menu == "5":
            remove_stock(products)
        elif menu == "6":
            show_category(products)
        elif menu == "7":
            calculate_inventory_value(products)
        elif menu == "8":
            count_products(products)
        elif menu == "9":
            sort_by_price(products)
        elif menu == "0":
            print("Вы вышли из системы")
            break
        else:
            print("Неверный ввод")
        