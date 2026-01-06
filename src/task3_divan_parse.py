from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

import pandas as pd
import matplotlib.pyplot as plt

# Импортируем модуль CSV
import csv

driver = webdriver.Chrome()
driver.get("https://www.divan.ru/category/divany")
time.sleep(5)

prices = driver.find_elements(By.CSS_SELECTOR, ".FullPrice_actual__Mio07")
print(prices)

# Открытие CSV файла для записи
with open('prices.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Price'])  # Записываем заголовок столбца

    # Записываем цены в CSV файл
    for price in prices:
        writer.writerow([price.text])

    # Закрытие драйвера
    driver.quit()

def clean_price(price: str) -> int:
    price = price.strip()
    if not price:
        raise ValueError("пустая строка")
    return int(price.replace('"', '').replace(' ', ''))

input_file = 'prices.csv'
output_file = 'cleaned_prices.csv'

with open(input_file, mode='r', encoding='utf-8') as infile, \
     open(output_file, mode='w', newline='', encoding='utf-8') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    header = next(reader)
    writer.writerow(header)

    for row in reader:
        if not row or row[0].strip() in ("", '""'):
            continue
        writer.writerow([clean_price(row[0])])

data = pd.read_csv('cleaned_prices.csv')
prices = data['Price']

print('Средняя цена на диваны:', prices.mean())

plt.hist(prices, bins=10, edgecolor='black')
plt.title('Гистограмма цен на диваны')
plt.xlabel('Цена')
plt.ylabel('Частота')
plt.show()