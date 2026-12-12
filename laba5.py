from math import*
from random import*

function = dict()

def f_input(*,type: type|None = None,
            string:str = '',
            key = lambda x: True,
            errStr = 'Что-то пошло не так, попробуйте снова.'):    
    if string!='':
        string+=': '
    while True:
        try:
            n = type(input(string)) if type is not None else input(string)
            if key(n):
                return n
            else:
                print(errStr)
        except ValueError:
            print('Неверный формат')
def f1():
    print('Программа заполняет массив указанного размера случайными числами из заданной пользователем области.')
    n = f_input(type=int,\
                string='Введите количество элементов массива',\
                key=lambda x:x>=0, errStr='Число не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    a = f_input(type=int, string='Введите начало диапазона')
    b = f_input(type=int, string='Введите конец диапазона')
    begin = min(a, b)
    end = max(a, b)

    num =[]
    sumNum = 0
    for i in range(0,n):
        num.append(randint(begin,end))
        sumNum += num[i]
    print(f'Получившийся массив:\n{num}\nСумма: {sumNum}\nСреднее арифметическое: {float(sumNum)/n}')

function[1]=f1

def f2():
    print('Программа выводит два массива.')
    num1 = []
    for i in range(1,26):
        num1.append(i)
    num2 = []
    for i in range(0,len(num1)):
        num2.append(num1[i])
    num2.append(100)
    num2.append(200)
    print(f'Первый массив:\n{num1}\nВторой, измененный массив:\n{num2}')

function[2]=f2

def f3():
    print('Программа заполняет массив случайными числами из заданного пользователем диапазона, затем из него формирует новый массив с отрицательными числами.')
    n = f_input(type=int, string='Введите количество элементов массива',key=lambda x:x>=0, errStr='Число не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотелb. Вы не пожалеете об этом?')
        return
    a = f_input(type=int, string='Введите начало диапазона (отрицательное число)', key=lambda x: x < 0, errStr='Число должно быть отрицательным.')
    b = f_input(type=int, string='Введите конец диапазона (положительное число)', key=lambda x: x > 0, errStr='Число должно быть положительным.')
    
    num1 = [randint(a,b) for i in range(n)]
    if not any(i<0 for i in num1):
        num1[randint(0, n - 1)] = randint(a, -1)
    num2 = []
    num3 = []
    for i in num1:
        if i<0:
            num2.append(i)
        else: num3.append(i)
    print(f'Исходный массив:\n{num1}\nМассив с отрицательными числами:\n{num2}\nМассив с положительными числами:\n{num3}')
function[3]=f3

def f4():
    print('Программа заполняет массив указанного размера случайными числами из заданной пользователем области и удаляет число под индексом, указанным пользователем.')
    n = f_input(type=int, string='Введите количество элементов массива', key=lambda x:x>=0, errStr='Количество элементов не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    a = f_input(type=int, string='Введите начало диапазона')
    b = f_input(type=int, string='Введите конец диапазона')
    begin = min(a,b)
    end = max(a,b)
    num =[]
    for i in range(0,n):
        num.append(randint(begin,end))
    print(f'Получившийся массив:\n{num}')

    k = f_input(type=int, string='Введите индекс элемента, который желаете удалить',\
                key=lambda x: x>0 and x<=len(num), errStr='Такого индекса не существует, попробуйте снова.')
    num2 = []
    for i in range(0,len(num)):
        if i==k-1:
            continue
        num2.append(num[i])
    print(f'Получившийся массив:\n{num2}')
function[4]=f4

def f5():
    print('Программа выводит числа Фибоначчи, указанные пользователем.')
    n = f_input(type=int, string='Введите количество чисел Фибоначчи', key=lambda x: x>=0, errStr='Количество чисел не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    num = [0]
    if n>1: num.append(1)
    if n>2:
        for i in range(2,n):
            num.append(num[i-1]+num[i-2])
    print(f'Полученный массив:\n{num}')
function[5]=f5

def f6():
    print('Программа делает что-то там с массивами, просто следуйте интсрукциям.')
    n = f_input(type=int, string='Введите количество элементов массива', key=lambda x: x>=0, errStr='Количество элементов не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    a = f_input(type=int, string='Введите начало диапазона')
    b = f_input(type=int, string='Введите конец диапазона')
    begin = min(a,b)
    end = max(a,b)
    num =[]
    min_el = end+1
    max_el = begin-1
    ind_min = 0
    ind_max = 0
    for i in range(0,n):
        num.append(randint(begin,end))
        if min_el>num[i]:
            min_el = num[i]
            ind_min = i
        if max_el<=num[i]:
            max_el = num[i]
            ind_max = i
    print(f'Исходный массив:\n{num}\nПервый минимальный элемент {min_el} находится на {ind_min+1} месте.\nПоследний максимальный элемент {max_el} находится на {ind_max+1} месте.')
    num2 = []
    for i in range(0,n):
        if num[i]%2==0:
            num2.append(num[i])
    print(f'Массив с только четными элементами:\n{num2}')
function[6]=f6

def f7():
    print('Программа делает что-то там с массивами, просто следуйте интсрукциям.')
    n = f_input(type=int, string='Введите количество элементов массива', key=lambda x: x>=0, errStr='Количество элементов не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    a = f_input(type=int, string='Введите начало диапазона')
    b = f_input(type=int, string='Введите конец диапазона')
    begin = min(a,b)
    end = max(a,b)
    num =[]
    for i in range(0,n):
        num.append(randint(begin,end))
    num2 = []
    for i in range(0,n):
        if num[i]%2==0:
            num2.append(num[i]*2)
        else: num2.append(0)
    print(f'Исходный массив:\n{num}')
    print(f'Массив видоизмененный обычный:\n{num2}')
function[7]=f7

def f8():
    print('Программа делает что-то там с массивами, просто следуйте интсрукциям.')
    n = f_input(type=int, string='Введите количество элементов массива', key=lambda x: x>=0, errStr='Количество элементов не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    a = f_input(type=int, string='Введите начало диапазона: ')
    b = f_input(type=int, string='Введите конец диапазона: ')
    begin = min(a,b)
    end = max(a,b)
    num =[]
    povtor = dict()
    for i in range(0,n):
        num.append(randint(begin,end))
        if num[i] in povtor:
            povtor[num[i]]+=1
        else: povtor[num[i]]=1
    max_pair = (0,0)
    for i in povtor.items():
        if max_pair[1]<i[1]:
            max_pair = i
    print(f'Исходный массив: {num}')
    print(f'Число {max_pair[0]} повторяется больше всего раз, а именно {max_pair[1]}')
function[8]=f8
   
def f9():
    print('Программа делает что-то там с массивами, просто следуйте интсрукциям.')
    n = f_input(type=int, string='Введите количество элементов массива', key=lambda x: x>=0, errStr='Количество элементов не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    a = f_input(type=int, string='Введите начало диапазона (отрицательное число)', key=lambda x: x < 0, errStr='Число должно быть отрицательным.')
    b = f_input(type=int, string='Введите конец диапазона (положительное число)', key=lambda x: x > 0, errStr='Число должно быть положительным.')
    num1 = [randint(a,b) for i in range(n)]
    if not any(i<0 for i in num1):
        num1[randint(0, n - 1)] = randint(a, -1)
    num2 = []
    for i in range(n):
        if i%2==1:
            num2.append(0)
        else: num2.append(abs(num1[i]))
    print(f'Исходный массив:\n{num1}\nИзмененный массив:\n{num2}')
function[9]=f9

def f10():
    print('Программа заполняет массив факториалами индексов.')
    n = f_input(type=int, string='Введите количество элементов массива', key=lambda x: x>=0, errStr='Количество элементов не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    num = []
    for i in range(0,n):
        suma = 1
        for j in range(0,i+1):
            suma*=j+1
        num.append(suma)
    print(f'Массив факториалов индексов:\n{num}')
function[10]=f10

def f11():
    print('Программа удаялет все значения, указанные пользователем, из массива.')
    n = f_input(type=int, string='Введите количество элементов массива', key=lambda x: x>=0, errStr='Количество элементов не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    a = f_input(type=int, string='Введите начало диапазона')
    b = f_input(type=int, string='Введите конец диапазона')
    begin = min(a,b)
    end = max(a,b)
    num =[]
    povtor = dict()
    for i in range(0,n):
        num.append(randint(begin,end))
    print(f'Исходный массив:\n{num}')
    x = f_input(type=int, string='Введите значение, которое нужно убрать из  массива')
    num2 = []
    for i in range(0,n):
        if num[i]==x:
            continue
        num2.append(num[i])
    print(f'Массив без чисел {x}:\n{num2}')
function[11]=f11

def f12():
    print('Программа позволяет вставить заданное значение в указанное место массива.')
    n = f_input(type=int, string='Введите количество элементов массива', key=lambda x: x>=0, errStr='Количество элементов не может быть отрицательным.')
    if n == 0:
        print('Массив пустой, как вы того и хотело. Вы не пожалеете об этом?')
        return
    a = f_input(type=int, string='Введите начало диапазона')
    b = f_input(type=int, string='Введите конец диапазона')
    begin = min(a,b)
    end = max(a,b)
    num =[]
    num2 = []
    povtor = dict()
    for i in range(0,n):
        num.append(randint(begin,end))
        num2.append(num[i])
    print(f'Исходный массив:\n{num}')
    while True:
        ind = f_input(type=int, string='Введите номер места, куда вставить значение', key=lambda x: x>=0 and x<=len(num2)+1, errStr='Такого индекса не существует, попробуйте снова.')
        if ind==0:
            return
        value = f_input(type=int, string='Введите само значение')
        num2.insert(ind-1,value)
        print(f'Измененный массив:\n{num2}')
        print('Чтобы выйти, введите 0.')

function[12]=f12

def main()->None:
    while True:
        func = f_input(type=int,\
                    string='Введите номер задания (1-12) или 0 для возврата в меню: ',\
                    errStr='Введите целое число, большее или равное нулю',\
                    key=lambda x: x>=0)
        if func == 0:
            break
        elif func in function:
            function[func]()
            print('\n')
        else:
            print('Такого задания нет.')
if __name__ == '__main__':
    main()