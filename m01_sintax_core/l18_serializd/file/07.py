file = None

try:
    file = open('example_2.txt', 'a')
    file.write("\n" + "Hello world")
    file.close()
except FileNotFoundError:
    print("File not found")
finally:
    while file:
        file.close()
