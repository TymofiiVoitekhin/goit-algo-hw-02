from queue import Queue
import time

# Створити чергу заявок
queue = Queue()

# Функція generate_request():
#     Створити нову заявку
#     Додати заявку до черги

request_number = 0

def generate_request():
    global request_number
    request_number += 1
    return queue.put(request_number)

# Функція process_request():
#     Якщо черга не пуста:
#         Видалити заявку з черги
#         Обробити заявку
#     Інакше:
#         Вивести повідомлення, що черга пуста

def process_request():
    if not queue.empty():
        current_request = queue.get()
        print("Обробляється заявка №", current_request)
    else:
        print("Черга пуста")


# Головний цикл програми:
#     Поки користувач не вийде з програми:
#         Виконати generate_request() для створення нових заявок
#         Виконати process_request() для обробки заявок

if __name__ == "__main__":

    print ("Сервісний центр відкрився")

    try:
        while True:
            generate_request()
            process_request()
            time.sleep(1)
    except KeyboardInterrupt:
        print ("            Сервісний центр зачинився")