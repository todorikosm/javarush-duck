def check_number(value):
    if value < 0:
        raise Exception("Sorry, no numbers below zero")

try:
    check_number(-5)
except Exception as e:
    print(f"Исключение поймано: {e}")