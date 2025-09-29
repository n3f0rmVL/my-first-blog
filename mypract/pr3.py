from wsgiref.validate import check_headers


def get_message():
    return "Hello METANIT.COM"
message = get_message()
print(message)
print(get_message())
def double(number):
    return 2 * number
result1 = double(4)
result2 = double(5)
print(f"result1 = {result1}")
print(f"result2 = {result2}")
def print_person(name, age):
    if age > 120 or age < 1:
        print("Invalid age")
        return
    print(f"Name: {name} Age: {age}")
print_person("Tom", 22)
print_person("Bob", -102)
'''
    Функция как тип, параметр и результат
    другой функции
'''
def say_hello(): print("Hello")
def say_goodbye(): print("Good Bye")
message = say_hello
message()
message = say_goodbye
message()
#переменная message выполняет say_hello
#потом переназначается на say_goodbye
def sum(a, b): return a + b
def multiply(a, b): return a * b
operation = sum
result = operation(5, 6)
print(result)
operation = multiply
print(operation(5, 6))
#Функция как параметр функции
def do_operation(a, b, operation):
    result = operation(a, b)
    print(f"result = {result}")
def sum(a, b): return a + b
def multiply(a, b): return a * b
do_operation(5, 4, sum)
do_operation(5, 4, multiply)
#в def задаётся функция a, b, операция
#и так и выполняется. a, b, умножить напр.
#Функция как результат функции
def sum(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def select_operation(choice):
    if choice == 1:
        return sum
    elif choice == 2:
        return subtract
    else:
        return multiply
operation = select_operation(1)
print(operation(10, 6))
operation = select_operation(2)
print(operation(10, 6))
operation = select_operation(3)
print(operation(10, 6))
#в зависимости от choice, select_operation
#возвращает sum, subtract, multiply
'''
    Лямбда-выражения
'''
square = lambda n: n * n
print(square(4))
print(square(5))
#лямбда принимает n, справда возвращаемое
#выражение
def square2(n): return n * n
print(square2(77))
#выполняется то же самое, но return
#лямбда-выражения сокращают определения
#но ограничены одним выражением
#нужны для передачи функц. в качестве парам.
#или возвращения в другой функции
def do_operation(a, b, operation):
    result = operation(a, b)
    print(f"result = {result}")
do_operation(5, 4, lambda a, b: a + b)
do_operation(5, 4, lambda a, b: a * b)
#тут не надо определять функции, чтобы
#передать в качестве параметра
#также и возвращения лямбда-выраж. из функц.
def select_operation(choice):
    if choice == 1:
        return lambda a, b: a + b
    elif choice == 2:
        return lambda a, b: a - b
    else:
        return lambda a, b: a * b
operation = select_operation(1)
print(operation(10, 6))
operation = select_operation(2)
print(operation(10, 6))
operation = select_operation(3)
print(operation(10, 6))
'''
    Преобразование типов
'''
a = 2
b = 2.5
c = a + b
print(c)
#Неявные преобразования
#тут int и float сложились, но
#разные типы не всегда сами складываются
#если один из операндов операции представляет комплексне число
#то другой операнд также преобразуется к тпиу complex
#иначе, если один из операндов float, второй тоже станет float
#иначе, оба операнда int, и преобразование не требуется
#Явные преобразования
a = "2"
b = 3
c = int(a) + b
print(c)
#для преобразования нужен тип()
a = "2"
b = 3
c = a + str(b)
print(c)
#тоже самое, но наоборот
a = int(True)
b = int(False)
#можно и так делать
#Численные значения можно float()
#Буквенные и числ. в str()
#Численные в int()
'''
    Область видимости переменных
'''
#Глобальный контекст
name = "Tom"
def say_hi():
    print("Hello", name)
def say_bye():
    print("Good bye", name)
say_hi()
say_bye()
#Переменная определена вне функции и доступна любой функции
#Локальный контекст
def say_hi():
    name = "Sam"
    surname = "Johnson"
    print("Hello", name, surname)
def say_bye():
    name = "Tom"
    print("Good bye", name)
say_hi()
say_bye()
#Тут name в функции, и только в ней
#Скрытие переменных
name = "Tom"
def say_hi():
    name = "Bob"
    print("Hello", name)
def say_bye():
    print("Good bye", name)
say_hi()
say_bye()
#Для изменения в локальной функции глобальной переменной,
#нужно слово global (иначе определится локальная)
name = "Tom"
def say_hi():
    global name
    name = "Bob"
    print("Hello", name)
def say_bye():
    print("Good bye", name)
say_hi()
say_bye()
#Выражение nonlocal
def outer():
    n = 5
    def inner():
        print(n)
    inner()
    print(n)
outer()
#При присвоении вложенной функции: n = 25
#будет создавться новая n, скрывающая
#n из окружающей внешней функц. outer
def outer():
    n = 5
    def inner():
        nonlocal n
        n = 25
        print(n)
    inner()
    print(n)
outer()
'''
    Замыкания
'''
#представляет функцию, запоминающую своё
#лексичекое окружение даже когда она выпол.
#вне своей области видимости
#Состоит из 3 компонентов:
#Внешняя функция, переменные/параметры, вложенная функция
def outer():
    n = 5
    def inner():
        nonlocal n
        n += 1
        print(n)
    return inner
fn = outer()
fn()
fn()
fn()
#десь функция outer определяет локал. перем. n
#это и есть лекс. окружение для внутр. функции
#fn и есть змыкание, объединяет две веши: функцию и окружение, в котором функция создана
#Применение параметров
def multiply(n):
    def inner(m): return n * m
    return inner
fn = multiply(5)
print(fn(5))
print(fn(6))
print(fn(7))
'''
    Декораторы
'''
#Декораторы модифицируют функцию, значения параметров и результат, не трогая исходный код функции
def select(input_func):
    def output_func():
        print("******************")
        input_func()
        print("******************")
    return output_func
@select
def hello():
    print("Hello METANIT.COM")
hello()
#Получение параметров функции в декораторе
def check(input_func):
    def output_func(*args):
        input_func(*args)
    return output_func
@check
def print_person(name, age):
    print(f"Name: {name} Age: {age}")
print_person("Tom", 38)
#print_person() принимает два параметра
#декоратор check()
#Получение результата функции
def check(input_func):
    def output_func(*args):
        result = input_func(*args)
        if result < 0: result = 0
        return result
    return output_func
@check
def sum(a, b):
    return a + b
result1 = sum (10, 20)
print(result1)
result2 = sum(10, -20)
print(result2)
'''
    Объектно-ориентированное программирование
class название_класса:
    атрибуты_класса
    методы_класса
'''
#Классы и объекты
class Person:
    pass
#pass это пустой оператор
class Person:
    pass
tom = Person()
bob = Person()
#Конструкторы
class Person:
    #конструктор
    def __init__(self):
        print("Создание объекта Person")
tom = Person()
#Атрибуты объекта
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
tom = Person("Tom", 22)
print(tom.name)
print(tom.age)
tom.age = 37
print(tom.age)
#Подобным образом мы можем создавать разные объекты класса Person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
tom = Person("Tom", 22)
bob = Person("Bob", 43)
print(tom.name)
print(bob.name)
#Необязательно определять атрибуты внутри класса, можно динамически вне кода
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
tom = Person("Tom", 22)
tom.company = "Microsoft"
print(tom.company)
#Методы классов
class Person:
    def say_hello(self):
        print("Hello")
tom = Person()
tom.say_hello()
#Для принятия других параметров, они после self, и при вызове нужны значения
class Person:
    def say(self, message):
        print(message)
tom = Person()
tom.say("Hello METANIT.COM")
#Для обращения к атрибутом и методам объекта внутри класса в его методах также self
'''
self.атрибут
self.метод
'''
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_info(self):
        print(f"Name: {self.name} Age: {self.age}")
tom = Person("Tom", 22)
tom.display_info()
bob = Person("Bob", 43)
bob.display_info()
#Деструкторы
#Вызываются при удалении объекта
#Метод __del__(self)
class Person:
    def __init__(self, name):
        self.name = name
        print("Создан человек с именем", self.name)
    def __del__(self):
        print("Удалён человек с именем", self.name)
tom = Person("Tom")
#Объект Person создаётся, ссылка на него хранится в переменной tom
#Создание вызывают конструктор, завершение деструктор
#Другой пример:
class Person:
    def __init__(self, name):
        self.name = name
        print("Создан человек с именем", self.name)
    def __del__(self):
        print("Удалён человек с именем", self.name)
def create_person():
    tom = Person("Tom")
create_person()
print("Конец программмы")