import csv
import json
from datetime import datetime
from pathlib import Path
from uuid import uuid4
from models import MenuItem

BASE = Path(__file__).resolve().parent
SALES = BASE / 'sales.csv'
FIELDS = ('order_id', 'date', 'hour', 'item', 'category', 'quantity', 'price', 'amount')


def load_menu():
    with open(BASE / 'menu.json', encoding='utf-8') as file:
        items = json.load(file)
    return {item['code']: MenuItem(**item) for item in items}


def save_order(order):
    now = datetime.now()
    order_id = uuid4().hex[:12]
    rows = []
    for code, qty in order.get_cart().items():
        item = order.menu[code]
        rows.append((order_id, now.date().isoformat(), now.hour, item.name,
                     item.category, qty, item.get_price(), qty * item.get_price()))
    new_file = not SALES.exists() or SALES.stat().st_size == 0
    with open(SALES, 'a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        if new_file:
            writer.writerow(FIELDS)
        writer.writerows(rows)
    return order_id
