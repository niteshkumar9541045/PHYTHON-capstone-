from models import Bill, InvalidOrderError
from storage import load_menu, save_order


def display_menu(menu):
    categories = {item.category for item in menu.values()}
    print('\n========== FOOD MENU ==========')
    print('Categories: ' + ', '.join(sorted(categories)))
    for code, item in menu.items():
        print(f'{code}. {item.name:18} Rs.{item.get_price()}')


def main():
    menu = load_menu()
    order = Bill(menu)
    while True:
        print('\n===== CANTEEN BILLING SYSTEM =====')
        print('1. View food menu\n2. Add item\n3. Remove item\n4. View cart')
        print('5. Generate bill\n6. Sales analysis\n7. Exit')
        try:
            choice = int(input('Enter choice: '))
            if choice == 1:
                display_menu(menu)
            elif choice == 2:
                display_menu(menu)
                code = int(input('Item number: '))
                qty = int(input('Quantity: '))
                order.add(code, qty)
                print('Item added.')
            elif choice == 3:
                code = int(input('Item number to remove: '))
                order.remove(code)
                print('Item removed.')
            elif choice == 4:
                if not order.get_cart():
                    print('Cart is empty.')
                    continue
                order.display()
            elif choice == 5:
                if not order.get_cart():
                    print('Cart is empty.')
                    continue
                order_id = save_order(order)
                order.display()
                print(f'Order ID: {order_id}')
                order = Bill(menu)
            elif choice == 6:
                try:
                    from analysis import analyze_sales
                    analyze_sales()
                except ModuleNotFoundError:
                    print('Install libraries: python -m pip install pandas numpy matplotlib')
            elif choice == 7:
                print('Goodbye!')
                break
            else:
                print('Choose a number from 1 to 7.')
        except ValueError:
            print('Enter a valid whole number.')
        except InvalidOrderError as error:
            print(error)


if __name__ == '__main__':
    main()
