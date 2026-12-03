# Exercitiul 1

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


print(round(celsius_to_fahrenheit(0), 1))
print(round(celsius_to_fahrenheit(100), 1))
print(round(fahrenheit_to_celsius(32), 1))
print(round(fahrenheit_to_celsius(98.6), 1))

# Exercitiul 2

def stats(*numbers):
    if not numbers:
        raise ValueError("At least one number is required.")

    total = sum(numbers)

    return {
        "count": len(numbers),
        "total": total,
        "mean": total / len(numbers),
        "min": min(numbers),
        "max": max(numbers)
    }


print(stats(4, 8, 15, 16, 23, 42))
print(stats(5))

# Exercitiul 3

def greet(name, *, greeting="Hello", punctuation="!"):
    name = name.strip()

    if not name:
        raise ValueError("Name cannot be empty.")

    return f"{greeting}, {name}{punctuation}"


print(greet("Ana"))
print(greet("Mihai", greeting="Salut"))
print(greet("Elena", punctuation="."))
print(greet("Radu", greeting="Buna", punctuation="?"))

# Exercitiul 4

x = 10

def outer():
    x = 20

    def inner():
        print("inner", x)

    inner()
    print("outer", x)


outer()
print("global", x)


count = 0

def bump():
    global count
    count = count + 1


bump()
print(count)


count = 0

def bump(count):
    return count + 1


count = bump(count)
print(count)