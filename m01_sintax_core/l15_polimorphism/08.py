class Car:
    def move(self):
        pass

class Human:
    def move(self):
        pass

class Bird:
    def move(self):
        print("Кар!")

car = Car()
human = Human()
bird = Bird()

for it in [car, human, bird]:
    it.move()