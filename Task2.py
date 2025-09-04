from collections import deque


def checking_for_palindrom(text):
    text = text.lower().replace(" ", "")
    deq = deque(text.split())

    while len(deq) > 1:
        if deq.pop != deq.popleft:
            return False
    
    return True

if __name__ == "__main__":
    text = input("Введіть текст:    ")
    if checking_for_palindrom(text):
        print("Текст є паліндромом")
    else:
        print("Текст не є паліндромом")