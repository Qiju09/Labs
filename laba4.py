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
    print('Программа выводит кубы чисел из заданного пользователем диапазона.')
    a =f_input(type=int, string='Введите начало диапазона')
    b = f_input(type=int, string='Введите конец диапазона')

    if a<b:
         i = a
         while i<=b:
             print(f'{i}^3 = {pow(i,3)}')
             i+=1
    else:
         i = a
         while i>=b:
             print(f'{i}^3 = {pow(i,3)}')
             i-=1

function[1]=f1

def f2():
    print('Программа переводит фунты из заданного пользователем диапазона в килограммы.')
    a = f_input(type=int, string='Введите начало диапазона', key=lambda x: x>=0, errStr='Фунты не могут быть отрицательными, попробуйте снова')
    b = f_input(type=int, string='Введите конец диапазона', key=lambda x: x>=0, errStr='Фунты не могут быть отрицательными, попробуйте снова')
    funt = 0.453
    if a<b:
         i = a
         while i<=b:
             print(f'{i} фунт(а.ов) = {i*funt} кг')
             i+=1
    else:
         i = a
         while i>=b:
             print(f'{i} фунт(а.ов) = {i*funt} кг')
             i-=1

function[2]=f2

def f3():
    print('1 вариация: с использованием if')
    print('2 вариация: без использования if')
    if_or_no=f_input(type=int, string='Выберите номер вариации и введите число', key=lambda x: x in [1, 2], errStr='Введите 1 или 2')
    if if_or_no == 1:
        print('Программа выводит четные числа из заданного пользователем диапазона.')
        a = f_input(type=int, string='Введите начало диапазона')
        b = f_input(type=int, string='Введите конец диапазона')

        if a<b:
             i = a
             while i<=b:
                 if i%2==1:
                    print(f'{i} нечетное')
                 i+=1
        else:
             i = a
             while i>=b:
                 if i%2==1:
                    print(f'{i} нечетное')
                 i-=1
    elif if_or_no==2:
        print('Программа выводит нечетные числа из заданного пользователем диапазона.')
        a = f_input(type=int, string='Введите начало диапазона')
        b = f_input(type=int, string='Введите конец диапазона')

        if a<b:
             i = a+abs(a%2-1)
             while i<=b:
                print(f'{i} нечетное')
                i+=2
        else:
             i = a-abs(a%2-1)
             while i>=b:
                print(f'{i} нечетное')
                i-=2

function[3]=f3

def f4():
    a = f_input(type=int, string='Введите целое число, для которого нужно вывести таблицу умножения')
    for i in range(1,11):
        print(f'{a} * {i} = {a*i}')

function[4]=f4

def f5():
    print('Программа генерирует n чисел из заданного пользователем диапазона и выводит их сумму.')
    a = f_input(type=int, string='Введите начало диапазона')
    b = f_input(type=int, string='Введите конец диапазона')
    n = f_input(type=int, string='Введите кол-во чисел',key=lambda x: x>0, errStr='Количество чисел должно быть положительным числом')
    rand_num = [0]*n
    sum = 0
    for i in range(0, len(rand_num)):
        rand_num[i]=randint(min(a,b),max(a,b))
        sum+=rand_num[i]
        print(f'Число {i+1}: {rand_num[i]}')
    print(f'Сумма чисел: {sum}')
function[5]=f5

def if_para(func1, func2,*, key=lambda x,y: x<y,errorStr='Что-то пошло не так, попробуйте снова'):
    while True:
       arg1 = func1()
       arg2 = func2()
       if key(arg1,arg2):
           return arg1, arg2
       else:
           print(errorStr)

def f6():
    print('Программа определяет средние баллы по классам.')
    count_class = f_input(type=int, string='Введите количество классов', key=lambda x: x>0, errStr='Количество классов должно быть положительным числом')
    min_child, max_child = if_para(lambda: f_input(type=int, string='Введите минимальное количество учеников в классе', key=lambda x: x>0, errStr='Количество учеников должно быть положительным числом'),\
                                    lambda: f_input(type=int, string='Введите максимальное количество учеников в классе', key=lambda x: x>0, errStr='Количество учеников должно быть положительным числом'),\
                                    errorStr='Минимальное количество учеников не может быть больше максимального')
    min_bal, max_bal = if_para(lambda: f_input(type=int, string='Введите минимальный балл', key=lambda x: x>=0, errStr='Баллы не могут быть отрицательными'),\
                                lambda: f_input(type=int, string='Введите максимальный балл', key=lambda x: x>=0, errStr='Баллы не могут быть отрицательными'),\
                                errorStr='Минимальный балл не может быть больше максимального')
    for i in range(1,count_class+1):
        count_child = randint(min_child,max_child)
        child = [0]*count_child
        sum_b = 0.0
        for j in range(count_child):
            child[j]=randint(min_bal,max_bal)
            sum_b+=child[j]
        sum_b/=count_child
        print(f'{i}-й класс: учеников {count_child}, средний балл {sum_b}')
function[6]=f6

def f7():
    print('Программа выводит сумму вклада и прирост.')
    s = f_input(type=float,string='Введите первоначальную сумму вклада', key=lambda x: x>0, errStr='Сумма вклада должна быть положительным числом')
    k = f_input(type=float,string='Введите годовой процент', key=lambda x: x>=0, errStr='Годовой процент не может быть отрицательным')
    n = f_input(type=int,string='Введите срок вклада (месяцы)', key=lambda x: x>0, errStr='Срок вклада должен быть положительным числом')
    for i in range(1,n+1):
        denga = s*(k/100)/12
        print(f'{i}-й месяц: сумма вклада {round(s+denga,2)} руб., прирост {round(denga,2)} руб.')
        s+=denga

function[7]=f7

def f8():
    print('Программа числа дней с отрицательной температурой.')
    n = f_input(type=int,string='Введите кол-во дней в месяце (28-31)', key=lambda x: 28<=x<=31, errStr='Количество дней в месяце должно быть между 28 и 31')
    min_t,max_t=if_para(lambda: f_input(type=float,string='Введите минимальную температуру (не ниже -90)', key=lambda x: x>=-90, errStr='Минимальная температура не может быть ниже -90'),\
                    lambda: f_input(type=float,string='Введите максимальную температуру (не выше 57)', key=lambda x: x<=57, errStr='Максимальная температура не может быть выше 57'),\
                    errorStr='Минимальная температура не может быть больше максимальной')
    count_cold_day = 0
    for i in range(0,n):
        int_minT = int(min_t*10)
        int_maxT = int(max_t*10)
        temp = float(randint(int_minT,int_maxT))
        temp = float(temp/10)
        if temp<0:
            print(f'{i+1}-го числа температура была {temp} ℃')
            count_cold_day+=1
    print(f'количество дней с отрицательной температурой: {count_cold_day}')

function[8]=f8

def f9():
    n = 0
    print('Программа проводит тест на знание таблицы умножения.')
    n = f_input(type=int,string='Введите количество вопросов', key=lambda x: x>=0, errStr='Количество вопросов не может быть отрицательным числом')
    if n == 0:
        print('Вы выбрали 0 вопросов... Ладно')
        return
    count_true_otv = 0
    for i in range(0,n):
        rand_a = randint(1,9)
        rand_b = randint(1,9)
        otvet = 0
        while True:
            try:
                otvet = int(input(f'{rand_a} * {rand_b} = '))
                break
            except ValueError:
                print('Вы ввели что-то не так, попробуйте еще раз.')
        if otvet!=rand_a*rand_b:
            print('Неправильно (')
        else:
            print('Правильно!!')
            count_true_otv+=1
    print(f'Верных ответов: {count_true_otv}')

function[9]=f9

def f10():
    a = f_input(type=int,string='Введите многоразрядное число')
    a=abs(a)
    i = 0
    maxNum = -1
    indexNum = []
    while a//(10**i)>0 or i==0:
        num = (a//(10**i))%10
        if num>maxNum:
            maxNum = num
            indexNum.clear()
            indexNum.append(i)
        elif num==maxNum:
            indexNum.append(i)
        i+=1

    print(f'Максимальная цифра в числе {maxNum}, номера ее разрядов: ',end='')
    for i in indexNum:
        print(f'{i} ',end='')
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