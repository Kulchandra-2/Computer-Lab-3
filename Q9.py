in_celcius = [36.5, 37.0, 39.2, 35.6, 38.7]
in_farhenheit = map(lambda temp: (9 / 5) * temp + 32, in_celcius) fahrenheit_list = list(in_farhenheit)
print(fahrenheit_list)

above_hundred = filter(lambda x: x > 100, fahrenheit_list) print(list(above_hundred))
