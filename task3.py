class Product():


    def __init__(self, name, price, product_id):

        self.name = name

        self.price = price

        self.product_id = product_id


    def get_info(self):

        return f"Product: {self.name}, price: {self.price} rub"
    


class Cart:

    def __init__(self):

        self.items = []

        self.sum = 0

    def add_product(self, product):

        self.items.append(product)


    def remove_product(self, product_id):

        for idx, item in enumerate(self.items):

            if item.product_id == product_id:

                del self.items[idx]

                break


    
    def total_price(self):

        sum = 0

        for i in self.items:

            sum += i.price

        self.sum = sum

        return self.sum
    
    def clear(self):

        self.items = []

        self.sum = 0


class Order():

    def __init__(self, order_id, cart, customer_name):

        self.order_id = order_id

        self.cart = cart

        self.customer_name = customer_name

        self.is_paid = False

    def get_total(self):

        return self.cart.total_price()
    
    def pay(self):

        self.is_paid = True

        return f'Order number: {self.order_id}, paid {self.get_total()}'

    def receipt(self):
        receipt_str = f'Заказ №{self.order_id}\n'
        receipt_str += f'Покупатель: {self.customer_name}\n'
        receipt_str += '---\n'
        for i in self.cart.items:
            receipt_str += i.get_info() + '\n'
        receipt_str += '---\n'
        receipt_str += f'Итого: {self.cart.total_price()} руб.\n'
        receipt_str += f'Оплачен: {"Да" if self.is_paid else "Нет"}'
        return receipt_str

        


# Тест 1: товар и корзина
p1 = Product("Ручка", 30, 1)
p2 = Product("Тетрадь", 50, 2)
cart = Cart()
cart.add_product(p1)
cart.add_product(p2)
assert cart.total_price() == 80
cart.add_product(p1)
assert cart.total_price() == 110
print("Тест 1 пройден")

# Тест 2: удаление товара из корзины
cart.remove_product(1)  # удаляет одну ручку
assert cart.total_price() == 80
cart.remove_product(99)  # нет такого — ничего не меняется
assert cart.total_price() == 80
print("Тест 2 пройден")

# Тест 3: очистка корзины
cart.clear()
assert cart.total_price() == 0
assert len(cart.items) == 0
print("Тест 3 пройден")

# Тест 4: заказ и оплата
cart = Cart()
cart.add_product(Product("Хлеб", 40, 3))
order = Order(10, cart, "Петр")
assert order.get_total() == 40
assert order.is_paid == False
order.pay()
assert order.is_paid == True
assert "оплачен" in order.receipt().lower()
print("Тест 4 пройден")