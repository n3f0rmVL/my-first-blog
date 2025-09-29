age = 22
weight = 58
result = age > 21 and weight == 58
print(result)
'''
    Логические операции (пример выше тоже относится)
'''
#Операндами оператора and могут быть любые значения
result = 4 and "w"
print(result) #4 = True, возвр. знач. посл. операнда
result = 0 and "w"
print(result) #Аналогично примеру выше
#or (сложение) прим. к двум операндам
#x or y
#or оценивает выраж. x, если оно = True, его знач. возвр., и наоборот
age = 22
isMarried = False
result = age > 21 or isMarried
print(result)
#Вновь любые значения
result = 4 or "w"
print(result)
result = 0 or "w"
print(result)
'''
    Оператор in
'''
#значение in набор_значений
#По-сути действия проверяет наличие подстроки
message = "hello world!"
hello = "hello"
print(hello in message)
#Подстрока hello есть
gold = "gold"
print(gold in message)
#Подстроки gold нет в переменной message
#Для обратной проверки используем not in
message = "hello world!"
hello = "hello"
print(hello not in message) #F ведь hello есть
gold = "gold"
print(gold not in message) #T ведь gold нет
'''
    Условная конструкция if
'''
#Условные конструкции в зависимости от значения направляют
#Выполнение программы по подходящему пути
'''
if логические_выражение
    инструкции
[elif логическое выражение:
    инструкции]
[else:
    инструкции]
'''
language = "english"
if language == "english":
    print("Hello")
print("End")
#Условия выполняются, вывод Hello \n\"End\"
'''
    Else
'''
language = "russian"
if language == "english":
    print("Hello")
else:
    print("Привет")
print("End")
#Конструкций может быть несколько
language = "russian"
if language == "english":
    print("Hello")
    print("World")
else:
    print("Привет")
    print("Мир")
'''
    Elif
'''
language = "german"
if language == "english":
    print("Hello")
    print("World")
elif language == "german":
    print("Hallo")
    print("Welt")
else:
    print("Привет")
    print("Мир")
#Можно определить для разных условий
language = "german"
if language == "english":
    print("Hello")
elif language == "german":
    print("Hallo")
elif language == "french":
    print("Salut")
else:
    print("Привет")
'''
    Вложенные конструкции if
'''
language = "english"
daytime = "morning"
if language == "english":
    print("English")
    if daytime == "morning":
        print("Good morning")
    else:
        print("Good evening")
#Если не утро, значит вечер (если упростить)
#Чтобы были все времена суток, можно добавить elif
language = "english"
daytime = "night"
if language == "english":
    print("Language is english")
    if daytime == "morning":
        print("Good morning, pal!")
    elif daytime == "afternoon":
        print("Good afternoon, mister!")
    elif daytime == "evening":
        print("Good evening, sir!")
    else:
        print("It's late, you should go home sir")
#В принципе, можно и через elif это сделать
language = "english"
daytime = "night"
if language == "english":
    print("Language is english")
    if daytime == "morning":
        print("Good morning, pal!")
    elif daytime == "afternoon":
        print("Good afternoon, mister!")
    elif daytime == "evening":
        print("Good evening, sir!")
    elif daytime == "night":
        print("It's late, you should go home sir")
#Однако else полезен, если ни один из вариантов не подходит
#Например, вывести "Сейчас нет доступных заказов" в приложении
#Также важны отступы
language = "english"
daytime = "morning"
if language == "english":
    print("English")
if daytime == "morning":
    print("Good morning")
else:
    print("Good evening")
#Здесь они не в одной конструкции, каждый if начинается с начала,
#А не вытекает из предыдущего, как это было в:
'''
language = "english"
daytime = "morning"
if language == "english":
    print("English")
    if daytime == "morning":
        print("Good morning")
    else:
        print("Good evening")
'''
#Можно размещать конструкции if/elif/else в блоках elif и else
language = "russian"
daytime = "morning"
if language == "english":
    if daytime == "morning":
        print("Good morning")
    else:
        print("Good evening")
else:
    if daytime == "morning":
        print("Доброе утро")
    else:
        print("Добрый вечер")
#В первой конструкции проверяется язык
#Он не совпадает, и выполняется вторая конструкция
#И в ней после проверки условий ещё одна из двух конструкций
'''
    Циклы
'''
#Есть циклы while и for
'''
while условное_выражение
    инструкции
'''
#Пока что-то True, след. блок инструкций выполняется
#Все инструкции цикла while идут с отступоп от него
number = 1
while number < 5:
    print(f"number = {number}")
    number += 1
print("Работа программы завершена")
#Сначала номер 1. Пока номер менее 5-ти, выводится print
#Но, после вывода выполняется прибавление +1
#Так, мы получаем результат, пока он < 5, а затем
#По завершению цикла идёт конструкция более высокого уровня
#Также, можно определить else, выполняемый при знач. False
number = 1
while number < 5:
    print(f"number = {number}")
    number += 1
else:
    print(f"number = {number}. Работа цикла завершена")
print("Работа программы завершена")
#Всё то же, но когда инструкция после while становится False
#Производится else
#Это полезно, если условие изначально False
number = 10 #то есть не < 5
while number < 5:
    print(f"number = {number}")
    number += 1
else:
    print(f"number = {number}. Работа цикла завершена")
print("Работа программы завершена")
'''
for переменная in набор_значений:
    инструкции
'''
message = "Hello"
for c in message:
    print(c)
#Цикл помешает буквы слова Hello в переменную поочерёдно
#В связке с for обычно range(), она генерирует числ. последов.
for n in range(10):
    print(n, end=" ")
print("\n\"И теперь изменим значение промежутков\"")
#Значение end влияет на промежутки
for n in range(10):
    print(n, end=".")
print("\n\"Теперь добавим отсчёт с мин. значения\"")
#Также можно передать мин. знач. диапазона
for n in range(4, 10):
    print(n, end=" ")
print("\n\"Есть третий параметр, указывающий на приращение\"")
#Собственно, в print'е объяснил что сейчас сделаю
for n in range(0, 10, 2):
    print(n, end= " ")
print("\n\"Добавим конструкцию else\"")
#Сюда также подходит блок else
message = "Hello"
for c in message:
    print(c)
else:
    print(f"Последний символ: {c}. Цикл завершён");
print("Работа программы завершена")
'''
    Вложенные циклы
'''
i = 1
j = 1
while i < 10:
    while j < 10:
        print(i * j, end="\t")
        j += 1
    print("\n")
    j = 1
    i += 1
#Внутренний цикл 9 раз срабатывает в рамках одной интерации внешнего
#В каждой итерации выводится произведение i * j, затем j + 1
#Когда внутренний цикл завершён, j сбрасывается в 1, а i + 1
#И переходит к след. итерации внешнего цикла
#Так, пока i не станет равна 10, цикл сработает 81 раз для всех итер.
#Здесь \t табуляция, и \n перенос на новую строку
'''
Подобным образом можно определять вложенные циклы for:
'''
for c1 in "ab":
    for c2 in "ba":
        print(f"{c1}{c2}")
#Сверяется и выводится в таком порядке
'''
1b  2b  a3  a4  
1a  b2  3a  b4
'''
'''
    Выход из цикла (break/continue)
'''
#break используется, если условия несовместимы с дальнейшим выполн.
number = 0
while number < 5:
    number += 1
    if number == 3 :
        break
    print(f"number = {number}")
print("\n\" \"")
#Заменим на continue
number = 0
while number <5:
    number += 1
    if number == 3 :
        continue
    print(f"number = {number}")
'''
    Функции
def имя_функции ([параметры]):
    инструкции
'''
#def say_hello():
#    print("Hello")
#say_hello()
#Если функция имеет одну инструкцию, можно разм. на 1-й строке
#def say_hi(): print("Hi")
#say_hi()
'''
    Локальные функции
'''
#def print_messages():
#    def say_hello(): print("Hello")
#    def say_goodbye(): print("Good Bye")
#    say_hello()
#    say_goodbye()
#print_messages()
'''
    Организация программы и функция main
'''
def main():
    say_hello()
    say_goodbye()
def say_hello():
    print("Hello")
def say_goodbye():
    print("Good Bye")
main()
#main вызывает функции, они позже забиваются, и выводятся
'''
    Параметры функции
'''
def say_hello(name):
    print(f"Hello, {name}")
say_hello("Tom")
say_hello("Bob")
say_hello("Alice")
#Параметр name при вызове функции можно изменить
#def print_person(name, age):
#    print(f"Name: {name}")
#    print(f"Age: {age}")
#print_person("Tom", 37)
'''
    Значения по умолчанию
'''
def say_hello(name="Tom"):
    print(f"Hello, {name}")
say_hello()
say_hello("Bob")
#Параметр name стал необязательным, ведь уже есть значение
#Если параметров несколько, обязательные должны идти первыми
def print_person(name, age = 18):
    print(f"Name: {name} Age: {age}")
print_person("Bob")
print_person("Tom", 37)
#Все параметры можно сделать необязательными
def print_person(name = "Tom", age = 18):
    print(f"Name: {name} Age: {age}")
print_person()
print_person("Bob")
print_person("Sam", 37)
'''
    Передача значений параметрам по имени
'''
def print_person(name, age):
    print(f"Name: {name} Age: {age}")
print_person(age = 22, name = "Tom")
#Символ * устанавливает именованные параметры
#Которым значение передаётся только по имени
def print_person(name, *, age, company):
    print(f"Name: {name} Age: {age} Company: {company}")
print_person("Bob", age = 41, company = "Microsoft")
#age и company именованны
#Можно всё сделать именованным, поставив * перед списком
def print_person(*, name, age, company):
    print(f"Name: {name} Age: {age} Company {company}")
#Если наоборот определить параметры, со значением лишь по позиции
#можно использовать символ /
def print_person(name, /, age, company="Microsoft"):
    print(f"Name: {name} Age: {age} Company: {company}")
print_person("Tom", company="JetBrains", age = 24)
print_person("Bob", 41)
#Для одной функции можно определять одновременно позиц. и имен. парам.
def print_person(name, /, age = 18, *, company):
    print(f"Name: {name} Age: {age} Company: {company}")
print_person("Sam", company ="Google")
print_person("Tom", 37, company ="JetBrains")
print_person("Bob", company ="Microsoft", age = 42)
'''
    Неопределённое количество параметров
'''
def sum(*numbers):
    result = 0
    for n in numbers:
        result += n
    print(f"sum = {result}")
sum(1, 2, 3, 4, 5)
sum(3, 4, 5, 6)
'''
    Оператор return и возвращение результата из функции
def имя_функции ([параметры]):
    инструкции
    return возвращаемое_значение
'''
def get_message():
    return "Hello METANIT.COM"
#Результат функции можно присвоить переменной/исп. как значение
message = get_message()
print(message) #результ функции
print(get_message()) #можно передать результ функции