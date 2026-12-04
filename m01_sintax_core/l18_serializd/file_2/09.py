# Сериализация с помощью yaml

# Напишите программу, которая сериализует и десериализует объект Python с использованием модуля yaml.
# Объектом для сериализации будет словарь, содержащий информацию о фильме: название, режиссёр и год выпуска.

import yaml

film_info = {
    "название": "Матрица",
    "режиссёр": "Лана и Лилли Вачовски",
    "год выпуска": 1999
}

yaml_str = yaml.dump(film_info, default_flow_style=False)

deserialized_data = yaml.load(yaml_str, Loader=yaml.SafeLoader)

print("Сериализованная строка в формате YAML:")
print(yaml_str)

print("Десериализованный объект словаря:")
print(deserialized_data)