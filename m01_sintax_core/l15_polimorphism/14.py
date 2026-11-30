# Базовые классы.

# Создайте два базовых класса Base1 и Base2, каждый из которых имеет метод describe().
# Создайте производный класс Combined, который наследует от обоих базовых классов.
# Реализуйте метод describe() в каждом базовом классе. Вызовите метод describe() у объекта класса Combined.

# Напишите тут ваш код

class Base1:
    def describe(self):
        print("From Base1")


class Base2:
    def describe(self):
        print("From Base2")


class Combined(Base1, Base2):
    def describe(self):
        print("From Combined")
        super().describe()

com = Combined()
com.describe()