import csv
import random
from datetime import date, timedelta
from storage import SALES, FIELDS, load_menu


def generate_data():
    if SALES.exists() and SALES.stat().st_size > 0:
        print('sales.csv already exists. Sample data not overwritten.')
        return
    random.seed(101)
    menu = load_menu()
    start = date.today() - timedelta(days=6)
    with open(SALES, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(FIELDS)
        for i in range(80):
            item = menu[random.choice(list(menu))]
            qty = random.randint(1, 4)
            day = start + timedelta(days=i % 7)
            hour = random.choice([9, 10, 11, 12, 12, 13, 13, 14, 15, 16])
            writer.writerow((f'SAMPLE-{i+1:03}', day.isoformat(), hour, item.name,
                             item.category, qty, item.get_price(), qty * item.get_price()))
    print('80 sample sales records created.')


if __name__ == '__main__':
    generate_data()
