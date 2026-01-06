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

