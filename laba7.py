from random import*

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

function = dict()

def printArray2D(array: list[list])->None:
    for i in array:
        for j in i:
            print(j,end='\t')
        print(end='\n')

def f1():
    print('Эта программа генерирует двумерный массив случайных чисел из заданного пользователем диапазона.')
    m = f_input(type=int,string='Введите кол-во строк массива',key= lambda x: x>=2,errStr='Количество строк не может быть меньше 2.')
    n = f_input(type=int,string='Введите кол-во столбцов массива',key= lambda x: x>=2,errStr='Количество столбцов не может быть меньше 2.')
    x = f_input(type= int,string='Введите начало диапазона (целое число)')
    y = f_input(type=int,string='Введите конец диапазона (целое число)')

    begin = min(x,y)
    end = max(x,y)

    num = [[randint(begin,end) for _ in range(n)] for _ in range(m)]

    print('Получившийся массив без знака * при выводе:')
    for i in num:
        print(i)
    print('Тот же массив, но со знаком * при выводе:')
    for i in num:
        print(*i) 
function[1]=f1

def f2():
    print('Эта программа генерирует двумерный массив случайных чисел из заданного пользователем диапазона и удаляет заданные строку и столбец.')
    m = f_input(type=int,string='Введите кол-во строк массива',key= lambda x: x>=2,errStr='Количество строк не может быть меньше 2.')
    n = f_input(type=int,string='Введите кол-во столбцов массива',key= lambda x: x>=2,errStr='Количество столбцов не может быть меньше 2.')
    x = f_input(type= int,string='Введите начало диапазона (целое число)')
    y = f_input(type=int,string='Введите конец диапазона (целое число)')

    begin = min(x,y)
    end = max(x,y)

    num = [[randint(begin,end) for _ in range(n)] for _ in range(m)]
    print('Исходный массив:')
    printArray2D(num)
    del_m = f_input(type=int,string='Введите номер строки (начиная с 1), которую хотите удалить',\
                    key=lambda x: 0<x<=m, errStr='Такой строки не существует.')
    del_n = f_input(type=int, string='Введите номер столбца (начиная с 1), который хотите удалить',\
                    key=lambda x: 0<x<=n,errStr='Такого столбца не существует')
    newNum = []# [[(num[i][j] if i!=del_n-1) for i in range(n)] if j!=del_m-1 for j in range(m)]
    for i in range(m):
        if i!= del_m-1:
            d = []
            for j in range(n):
                if j!=del_n-1:
                    d.append(num[i][j])
            newNum.append(d)
    print('Получившийся массив:')
    printArray2D(newNum)
function[2]=f2

def f3():
    print('Эта программа генерирует двумерный массив случайных чисел из заданного пользователем диапазона и заменяет элемент с указанным индексом.')
    m = f_input(type=int,string='Введите кол-во строк массива',key= lambda x: x>=2,errStr='Количество строк не может быть меньше 2.')
    n = f_input(type=int,string='Введите кол-во столбцов массива',key= lambda x: x>=2,errStr='Количество столбцов не может быть меньше 2.')
    x = f_input(type= int,string='Введите начало диапазона (целое число)')
    y = f_input(type=int,string='Введите конец диапазона (целое число)')

    begin = min(x,y)
    end = max(x,y)

    num = [[randint(begin,end) for i in range(n)] for j in range(m)]
    print('Исходный массив:')
    printArray2D(num)
    del_m = f_input(type=int,string='Введите номер строки элемента (начиная с 1), который хотите заменить',\
                    key=lambda x: 0<x<=m, errStr='Такой строки не существует.')
    del_n = f_input(type=int, string='Введите номер столбца элемента (начиная с 1), который хотите заменить',\
                    key=lambda x: 0<x<=n,errStr='Такого столбца не существует')
    value  = f_input(type=int,string = 'Введите новое значение')
    newNum = []
    for i in range(m):
            d = []
            for j in range(n):
                if j==del_n-1 and i == del_m-1:
                    d.append(value)
                else: d.append(num[i][j])
            newNum.append(d)
    print('Получившийся массив:')
    printArray2D(newNum)
function[3]=f3

def f4():
    print('Эта программа генерирует двумерный массив случайных чисел из заданного пользователем диапазона и заменяет главную и побочную дигонали заданными числами.')
    m = f_input(type=int,string='Введите кол-во строк массива',key= lambda x: x>=2,errStr='Количество строк не может быть меньше 2.')
    n = f_input(type=int,string='Введите кол-во столбцов массива',key= lambda x: x>=2,errStr='Количество столбцов не может быть меньше 2.')
    x = f_input(type= int,string='Введите начало диапазона (целое число)')
    y = f_input(type=int,string='Введите конец диапазона (целое число)')

    begin = min(x,y)
    end = max(x,y)

    num = [[randint(begin,end) for i in range(n)] for j in range(m)]
    print('Исходный массив:')
    printArray2D(num)

    mainDiag = f_input(type=int,string='Введите число для главной диагонали')
    subDiag = f_input(type=int,string='Введите число для побочной диагонали')

    for i in range(m):
        for j in range(n):
            if i==j:
                num[i][j]=mainDiag
            elif i==n-1-j:
                num[i][j]=subDiag
    print('Измененный массив:')
    printArray2D(num)
function[4]=f4

def f5():
    print('Эта программа генерирует двумерный массив случайных чисел из заданного пользователем диапазона и добавляет в конец строки сумму всех чисел в строке.')
    m = f_input(type=int,string='Введите кол-во строк массива',key= lambda x: x>=2,errStr='Количество строк не может быть меньше 2.')
    n = f_input(type=int,string='Введите кол-во столбцов массива',key= lambda x: x>=2,errStr='Количество столбцов не может быть меньше 2.')
    x = f_input(type= int,string='Введите начало диапазона (целое число)')
    y = f_input(type=int,string='Введите конец диапазона (целое число)')

    begin = min(x,y)
    end = max(x,y)

    num = [[randint(begin,end) for i in range(n)] for j in range(m)]
    print('Исходный массив:')
    printArray2D(num)

    for i in range(m):
        num[i].append(sum(num[i]))
    print('Измененный массив:')
    printArray2D(num)
function[5]=f5

def f6():
    print('Эта программа генерирует двумерный массив из мест в зале (0 - свободноб 1 - занято) и считает количество свободных и занятых мест в указанном ряду.')
    m = f_input(type=int,string='Введите кол-во строк массива',key= lambda x: x>=2,errStr='Количество строк не может быть меньше 2.')
    n = f_input(type=int,string='Введите кол-во столбцов массива',key= lambda x: x>=2,errStr='Количество столбцов не может быть меньше 2.')

    num = [[randint(0,1) for i in range(n)] for j in range(m)]
    print('Исходный массив:')
    printArray2D(num)

    row = f_input(type=int,string = 'Введите номер ряда, свободные и занятые места которого нужно посчитать (от 1)',\
                  key=lambda x: 0<x<=m, errStr='Такого ряда нет.')

    freeSeat = 0
    occupiedSeat = 0
    for i in num[row-1]:
        if i: freeSeat+=1
        else: occupiedSeat+=1
    print(f'Количество свободных мест: {freeSeat}\nКоличество занятых мест: {occupiedSeat}')
function[6]=f6

def f7():
    print('Эта программа генерирует двумерный массив случайного колличества студентов в группе из заданного пользователем диапазона и считает кол-во студентов на указаннов курсе.')
    m = f_input(type=int,string='Введите кол-во курсов (1-5)',key= lambda x: 5>=x>=2,errStr='Количество курсов не может быть меньше 2 и больше 5.')
    n = f_input(type=int,string='Введите кол-во групп',key= lambda x: x>=2,errStr='Количество групп не может быть меньше 2.')
    x = f_input(type= int,string='Введите начало диапазона (целое положительное число)',\
                key=lambda x: x>0,errStr='Число студентов не может быть отрицательным или нулевым.')
    y = f_input(type=int,string='Введите конец диапазона (целое положительное число)',\
                key=lambda x: x>0,errStr='Число студентов не может быть отрицательным или нулевым.')

    begin = min(x,y)
    end = max(x,y)

    num = [[randint(begin,end) for i in range(n)] for j in range(m)]
    print('Исходный массив:')
    printArray2D(num)

    curs = f_input(type=int,string = 'Введите курс, число студентов на котором нужно посчитать',\
                  key=lambda x: 0<x<=m, errStr='Такого курса нет.')
    countStud = sum(num[curs-1])
    print(f'Количество студентов на {curs}-ом курсе: {countStud}')
function[7]=f7

def f8():
    print('Эта программа генерирует двумерный массив со случайными зарплатами в течение года из заданного пользователем диапазона и считает зарплату за год.')
    m = f_input(type=int,string='Введите кол-во сотрудников (не меньше 2)',key= lambda x: x>=2,errStr='Количество сотрудников не может быть меньше 2.')
    n = 12
    x = f_input(type= int,string='Введите начало диапазона (целое положительное число)',\
                key=lambda x: x>=0,errStr='Зарплата не может быть отрицательной.')
    y = f_input(type=int,string='Введите конец диапазона (целое положительное число)',\
                key=lambda x: x>=0,errStr='Зарплата не может быть отрицательной.')

    begin = min(x,y)
    end = max(x,y)

    num = [[randint(begin,end) for i in range(n)] for j in range(m)]
    print('Исходный массив:')
    printArray2D(num)

    rab = f_input(type=int,string = 'Введите сотрудника, зарплату которого нужно посчитать',\
                  key=lambda x: 0<x<=m, errStr='Такого сотрудника нет нет.')
    oneSum = sum(num[rab-1])
    allSum = sum([(sum(x) if x!=rab-1 else oneSum) for x in num])

    print(f'Зарплата выбранного сотрудника: {oneSum}\nЗарплата всех сотрудников за год: {allSum}')
function[8]=f8

def f9():
    print('Эта программа генерирует двумерный массив со случайными доходами в течение года из заданного пользователем диапазона и считает средний ежемесячный доход.')
    m = f_input(type=int,string='Введите кол-во магазинов (не меньше 2)',key= lambda x: x>=2,errStr='Количество магазинов не может быть меньше 2.')
    n = 12
    x = f_input(type= int,string='Введите начало диапазона (целое положительное число)',\
                key=lambda x: x>=0,errStr='Доход не может быть отрицательным.')
    y = f_input(type=int,string='Введите конец диапазона (целое положительное число)',\
                key=lambda x: x>=0,errStr='Доход не может быть отрицательным.')

    begin = min(x,y)
    end = max(x,y)

    num = [[randint(begin,end) for i in range(n)] for j in range(m)]
    print('Исходный массив:')
    printArray2D(num)

    mag = f_input(type=int,string = 'Введите магазин, средний ежемесячный доход которого нужно посчитать',\
                    key=lambda x: 0<x<=m, errStr='Такого маазина нет нет.')

    sumMag = float(sum(num[mag-1]))/12
    print(f'Средний ежемесячный доход выбранного магазина: {sumMag}')
function[9]=f9

def f10():
    print('Эта программа лучшую группу по среднему баллу.')
    m = f_input(type=int,string='Введите кол-во групп (не меньше 2)',key= lambda x: x>=2,errStr='Количество групп не может быть меньше 2 и больше 5.')
    studx = f_input(type= int,string='Введите начало диапазона студентов в каждой группе (целое положительное число)',\
                key=lambda x: x>=0,errStr='Кол-во студентов не может быть отрицательным.')
    study = f_input(type=int,string='Введите конец диапазона студентов в каждой группе (целое положительное число)',\
                key=lambda x: x>=0,errStr='Кол-во студентов не может быть отрицательным.')
    x = f_input(type= int,string='Введите начало диапазона баллов (целое положительное число)',\
                    key=lambda x: x>=0,errStr='Балл не может быть отрицательным.')
    y = f_input(type=int,string='Введите конец диапазона баллов (целое положительное число)',\
                key=lambda x: x>=0,errStr='Балл не может быть отрицательным.')
    ekz = f_input(type=int,string='Введите кол-во экзаменов',key= lambda x: x>0,errStr='Количество экзаменов не может быть меньше 1.')

    begin = min(x,y)
    end = max(x,y)
    studBegin = min(studx,study)
    studEnd = max(studx,study)

    num = [[sum([randint(begin,end) for k in range(ekz)])/ekz for i in range(studBegin,studEnd)] for j in range(m)]
    mvpGrup = 0
    mvpBall = 0
    for i in range(m):
        countStud = len(num[i])
        midBall = sum(num[i])/countStud
        if midBall>mvpBall:
            mvpBall=midBall
            mvpGrup=i+1
        print(f'{i+1}-я группа: студентов {countStud}, средний балл {round(midBall,2)}')
    print(f'Наилучшая группа {mvpGrup}-я, средний балл {round(mvpBall,2)}')
function[10]=f10

def main()->None:
    while True:
        func = f_input(type=int,\
                    string='Введите номер задания (1-10) или 0 для возврата в меню: ',\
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