class InvalidOrderError(Exception):
    pass


class MenuItem:
    def __init__(self, code, name, category, price):
        self.code = code
        self.name = name
        self.category = category
        self.__price = price

    def get_price(self):
        return self.__price


class Order:
    def __init__(self, menu):
        self.menu = menu
        self.__cart = {}

    def add(self, code, quantity):
        if code not in self.menu or quantity <= 0:
            raise InvalidOrderError('Invalid item code or quantity.')
        self.__cart[code] = self.__cart.get(code, 0) + quantity

    def remove(self, code):
        if code not in self.__cart:
            raise InvalidOrderError('Item not in cart.')
        del self.__cart[code]

    def get_cart(self):
        return self.__cart.copy()

    def total(self):
        amounts = [self.menu[code].get_price() * qty
                   for code, qty in self.__cart.items()]
        return recursive_total(amounts)

    def display(self):
        for code, qty in self.__cart.items():
            item = self.menu[code]
            print(f'{item.name:18} {qty:3} x Rs.{item.get_price():3} = Rs.{qty * item.get_price()}')
        print(f'Total: Rs.{self.total():.2f}')


class Bill(Order):
    def display(self):
        print('\n========== CANTEEN BILL ==========')
        super().display()
        print('==================================')
        print('Thank you!')


def recursive_total(amounts, index=0):
    if index == len(amounts):
        return 0
    return amounts[index] + recursive_total(amounts, index + 1)
