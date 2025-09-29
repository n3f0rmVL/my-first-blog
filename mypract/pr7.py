'''
    Списки, кортежи и словари
Создание списка
'''
numbers = [1, 2, 3, 4, 5]
print(numbers)
letters = list("Hello")
print(letters)
numbers = [5] * 6
print(numbers)
'''
Обращение к элементам списка
'''
people = ["Tom", "Sam", "Bob"]
#получение элементов с начала списка
print(people[0])
print(people[1])
print(people[2])
#с конца
print(people[-2])
print(people[-1])
print(people[-3])
#для изм. элем. списка достаточно присвоить новое значение
people = ["Tom", "Sam", "Bob"]
people[1] = "Mike"
print(people[1])
print(people)
'''
Разложение списка
'''
people = ["Tom", "Bob", "Sam"]
tom, bob, sam = people
print(tom)
print(bob)
print(sam)
'''
Перебор элементов
'''
people = ["Tom", "Sam", "Bob"]
for person in people:
    print(person)
#можно и циклом while
people = ["Tom", "Sam", "Bob"]
i = 0
while i < len(people):
    print(people [i])
    i += 1
#для перебора функцией len() получаем длину списка
#с помощью счётчика i выводит по элементы, пока значение не сравняется с длинной списка
'''
Сравнение списков
'''
numbers1 = [1, 2, 3, 4, 5]
numbers2 = list([1, 2, 3, 4, 5])
if numbers1 == numbers2:
    print("numbers1 equal to numbers2")
else:
    print("numbers1 is not equal to numbers2")
#В данном случае оба списка будут равны
'''
Получение части списка
list[:end]: через end передаётся индекс элемента до которого надо копировать список
list[start:end]: парам. start указ на индекс элемента с которого надо копировать элементы
list[start:end:step]: парам. step указ. на шаг, через который будут копироваться элементы из списка, по умолч. равен 1
'''
people = ["Tom", "Bob", "Alice", "Sam", "Tim", "Bill"]
slice_people1 = people[:3]
print(slice_people1)
slice_people2 = people[1:3]
print(slice_people2)
slice_people3 = people[1:6:2]
print(slice_people3)
'''
Методы и функции по работе со списками
append(item)добавляет элемент item в конец списка
instert(index, item)добавляет item в список по индексу index
extend(items):добавляет набор элементов items в конец списка
remove(item)удаляет item. удаляется первое вхождение элемента
clear()удаляет все элементы из списка
index(item)возвращает индекс item
pop([index])удаляет и возвращает элемент по index, если индекс не передан, то удаляет посл. элемент
count(item)возвращает кол-во вхождений item в список
sort([key])сортирует элементы. по умолчанию по возрастанию, но с key можно передать функц. сортировки
reverse()расставляет все элементы в обратном порядке
copy()копирует список
'''
'''
Добавление и удаление элементов
'''
people = ["Tom", "Bob"]
people.append("Alice")
people.insert(1, "Bill")
people.extend(["Mike", "Sam"])
index_of_tom = people.index("Tom")
removed_item = people.pop(index_of_tom)
last_item = people.pop()
people.remove("Alice")
print(people)
people.clear()
print(people)
'''
Проверка наличия элемента
'''
people = ["Tom", "Bob", "Alice", "Sam"]
if "Alice" in people:
    people.remove("Alice")
print(people)
#выражение if alice возвращает true, если alice в списке people
'''
Удаление с помощью del
'''
people = ["Tom", "Bob", "Alice", "Sam", "Bill", "Kate", "Mike"]
del people[1]
print(people)
del people[:3]
print(people)
del people[1:]
print(people)
'''
Изменение подсписка
'''
nums = [10, 20, 30, 40, 50]
nums[1:4]=[11, 22]
print(nums)
'''
Подсчёт вхождений
'''
people = ["Tom", "Bob", "Alice", "Tom", "Bill", "Tom"]
people_count = people.count("Tom")
print(people_count)
'''
Сортировка
'''
#применяется sort() для возрастания
people = ["Tom", "Bob", "Alice", "Sam", "Bill"]
people.sort()
print(people)
#в обратном порядке reverse
people = ["Tom", "Bob", "Alice", "Sam", "Bill"]
people.sort()
people.reverse()
print(people)
'''
Фильтрация списка
'''
#исп. filter() уда передаётся фукнкц.-условие и фультр. список
#filter(fun, iter)
#fun функция-условие куда передаётся каждый элем. коллекц. и возвр. True, если соотв. условию
#iter фильтруемая коллекция
numbers = [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5]
def condition(number): return number > 1
result = filter(condition, numbers)
for n in result: print(n, end=" ")
'''
Проекция списка
'''
#map()
#map(fun, iter)
numbers = [ 1, 2, 3, 4, 5]
def square(number): return number * number
result = map(square, numbers)
for n in result: print(n, end=" ")
#и вот на лямбда-выражениях
numbers = [ 1, 2, 3, 4, 5]
result = map(lambda n: n * n, numbers)
for n in result: print(n, end=" ")
#или более сложные объекты
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
people = [ Person("Tom", 38), Person("Kate", 31), Person("Bob", 42),
           Person("Alice", 34), Person("Sam", 25) ]
#получаем из Person строку с именем
view = map(lambda p: p.name, people)
for person in view:
    print(person)
'''
Минимальное и максимальное значения
'''
numbers = [9, 21, 12, 1, 3, 15, 18]
print(min(numbers))
print(max(numbers))
'''
Копирование списков
'''
people1 = ["Tom", "Bob", "Alice"]
people2 = people1
people2.append("Sam")
print(people1)
print(people2)
#чтобы происходило копирование, но переменные указ. на разные списки, нужен метод copy():
people1 = ["Tom", "Bob", "Alice"]
people2 = people1.copy()
people2.append("Sam")
print(people1)
print(people2)
'''
Соединение списков
'''
people1 = ["Tom", "Bob", "Alice"]
people2 = ["Tom", "Sam", "Tim", "Bill"]
people3 = people1 + people2
print(people3)
'''
Списки списков
'''
people = [
    ["Tom", 29],
    ["Alice", 33],
    ["Bob", 27]
]
print(people[0])
print(people[0][0])
print(people[0][1])
#изменения аналогичны как с обычными списками
people = [
    ["Tom", 29],
    ["Alice", 33],
    ["Bob", 27]
]
person = list()
person.append("Bill")
person.append(41)
person.append(person)
print(people[-1])
people[-1].append("+79875433210")
print(people[-1])
people[-1].pop()
print(people[-1])
people[0] = ["Sam", 18]
print(people)
#перебор вложенных списков
people = [
    ["Tom", 29],
    ["Alice", 33],
    ["Bob", 27]
]
for person in people:
    for item in person:
        print(item, end=" | ")
'''
Списки и алгоритмы
'''
fact = lambda n: [1,0] [n>1] or fact(n-1) * n
print(fact(4))
'''
    Кортежи
'''
tom ("Tom", 23)
print(tom)
#значения можно без скобок
tom = "Tom", 23
print(tom)