import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from storage import BASE, SALES


def analyze_sales(show=True):
    if not SALES.exists():
        print('No sales recorded yet.')
        return
    try:
        data = pd.read_csv(SALES)
    except pd.errors.EmptyDataError:
        print('No sales recorded yet.')
        return
    for column in ['quantity', 'price', 'amount', 'hour']:
        data[column] = pd.to_numeric(data[column], errors='coerce')
    data['date'] = pd.to_datetime(data['date'], errors='coerce')
    data = data.dropna().drop_duplicates()
    data = data[(data['quantity'] > 0) & (data['amount'] > 0)
                & (data['hour'].between(0, 23)) & (data['price'] > 0)]
    if data.empty:
        print('No valid sales records.')
        return

    daily = data.groupby('date')['amount'].sum().sort_index()
    categories = data.groupby('category')['amount'].sum()
    hourly = data.groupby('hour')['amount'].sum().sort_index()
    order_totals = data.groupby('order_id')['amount'].sum()
    frequency = {}
    for item, qty in zip(data['item'], data['quantity']):
        frequency[item] = frequency.get(item, 0) + qty
    ranking = sorted(frequency.items(), key=lambda pair: pair[1], reverse=True)
    summary = (f'Total revenue: Rs.{np.sum(order_totals.to_numpy()):.2f}\n'
               f'Average bill: Rs.{np.mean(order_totals.to_numpy()):.2f}\n'
               f'Number of orders: {len(order_totals)}\n'
               f'Best seller: {ranking[0][0]} ({ranking[0][1]} units)\n'
               f'Peak revenue hour: {int(hourly.idxmax()):02d}:00\n'
               f'Highest revenue category: {categories.idxmax()}\n')
    print('\n' + summary)
    with open(BASE / 'insights.txt', 'w', encoding='utf-8') as file:
        file.write(summary)
        file.write('\nBest sellers (units):\n')
        for item, qty in ranking:
            file.write(f'{item}: {qty}\n')

    folder = BASE / 'charts'
    folder.mkdir(exist_ok=True)
    plt.figure(figsize=(8, 4))
    plt.plot(daily.index, daily.values, marker='o')
    plt.title('Daily revenue')
    plt.ylabel('Revenue (Rs.)')
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(folder / 'daily_revenue.png', dpi=150)

    plt.figure(figsize=(6, 4))
    plt.pie(categories.values, labels=categories.index, autopct='%1.1f%%')
    plt.title('Revenue by category')
    plt.tight_layout()
    plt.savefig(folder / 'category_revenue.png', dpi=150)

    plt.figure(figsize=(8, 4))
    plt.bar(hourly.index, hourly.values)
    plt.xticks(hourly.index)
    plt.xlabel('Hour of day (24-hour clock)')
    plt.ylabel('Revenue (Rs.)')
    plt.title('Peak-hour revenue analysis')
    plt.tight_layout()
    plt.savefig(folder / 'peak_hours.png', dpi=150)
    print('Charts and insights saved.')
    if show:
        plt.show()
    plt.close('all')
