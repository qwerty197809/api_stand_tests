# Импортируем модуль configuration, который, мы создали выше - он содержит настройки подключения и путь к документации
from http.client import responses

import configuration
import requests
import data
#Этот код отправляет HTTP GET-запрос к заданному URL-адресу, который складывается
#из базового адреса сервиса и пути к его документации, оба определены в модуле
#конфигурации. Затем он выводит HTTP-статус код ответа от сервера, который указывает
#на результат выполнения запроса.

# Определяем функцию get_docs, которая не принимает параметров
def get_users_table():
    return requests.get(configuration.URL_SERVICE+configuration.USERS_TABLE_PATH)
response=get_users_table()
print(response.status_code)

def post_new_user(body):
    return requests.post(configuration.URL_SERVICE+configuration.CREATE_USER_PATH,json=body ,headers=data.headers)

response=post_new_user(data.user_body)
print(response.status_code)
print(response.json())

def post_products_kits(product_ids):
    return requests.post(configuration.URL_SERVICE+configuration.PRODUCTS_KITS_PATH,json=product_ids ,headers=data.headers)

response=post_products_kits(data.product_ids)
print(response.status_code)
print(response.json())


