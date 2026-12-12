from math import*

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

def f1():
    print('Hello World!')
    print(2+3*4)
    print(2-3+4)
    print(2**3)
function[1] = f1

def f2():
    print('Программа запрашивает ввод целых чисел и выводит их сумму.')
    x=f_input(type=int,string='Введите первое число')
    y=f_input(type=int,string='Введите второе число')
    z = x+y
    print('Сумма чисел равна ',z)
function[2] = f2

def f3():
    print('Программа запрашивает ввод трех чисел и выводит их сумму, произведение и среднее арифметическое.')
    x=f_input(type=int,string='Введите первое число')
    y=f_input(type=int,string='Введите второе число')
    z=f_input(type=int,string='Введите третье число')
    print(f'Сумма чисел:{x}+{y}+{z} =',x+y+z)
    print(f'Произведение чисел: {x}*{y}*{z} =',x*y*z)
    print(f'Среднее арифметическое чисел: ({x}+{y}+{z})/3 =',(x+y+z)/3)
function[3] = f3

def f4():
    print(round(pi,2))
    print(round(e,3))
function[4] = f4

def f5():
    print('Программа находит длину гипотенузы прямоугольного треугольника по длинам катетов.')
    a = f_input(type=float,string='Введите длину первого катета',key=lambda x: x>0,errStr='Длина катета должна быть положительным числом')
    b = f_input(type=float,string='Введите длину второго катета',key=lambda x: x>0,errStr='Длина катета должна быть положительным числом')
    c = sqrt(a**2+b**2)
    print(f'Длина гипотенузы при катетах {a} и {b} = {c}')
function[5] = f5

def f6():
    p = f_input(type=float,string='Введите первоначальную сумму',key=lambda x: x>0,errStr='Сумма должна быть положительным числом')
    i = f_input(type=float,string='Введите годовую процентную ставку',key=lambda x: x>0,errStr='Процентная ставка должна быть положительным числом')
    t = f_input(type=int,string='Введите кол-во дней',key=lambda x: x>0,errStr='Кол-во дней должно быть положительным числом' )
    k = f_input(type=int,string='Введите кол-во дней в году(365 или 366)',key=lambda x: x==365 or x==366,errStr='В году должно быть 365 или 366 дней' )
    i=i/100
    s = p*(1+i*t/(k))
    print('Ваша сумма вклада: ',s)
function[6] = f6

def f7():
    x=f_input(type=float,string='Введите число, которое хотите возвести в степень')
    n = f_input(type=float,string='Введите степень, в которую хотите возвести число')
    print(x**n)
function[7]=f7

def f8():
    print('В компанию набираются сотрудники от 25 до 40 лет')
    age = f_input(type=int,string='Введите ваше полное количество лет',key=lambda x: x>0 and x<150,errStr='Возраст должен быть положительным числом и меньше 150')
    if age>=25 and age<=40:
        print('Вы подходите')
    else:
        print('К сожалению, Вы не подходите')
function[8]=f8

def f9():
    value = f_input(type=int,string='Введите общую выручку с реализации продуктов',key=lambda x: x>=0,errStr='Отрицательеная выручка не может быть')
    if value == 0 :
        print('Всё настолько плохо?\n')
        return
    age = f_input(type=int,string='Введите ваш стаж работы',key=lambda x: x>=0,errStr='Стаж работы не может быть отрицательным числом')
    comis = 0
    if value>=10**6 :
        comis=value*0.02
    else: comis = value*0.01
    print('Ваши комиссионные с продаж составляют ',comis, 'руб.')
    if age>=5:
        stag = value*0.005
        print('Ваши комиссионные за стаж составляют ', stag, 'руб.')
        print('Общие комиссионные: ', comis+stag, 'руб.')
function[9]=f9

def f10():
    age = f_input(type=int,string='Введите ваш возраст',key=lambda x: x>0 and x<150,errStr='Возраст должен быть положительным числом и меньше 150')
    if age>=11 and age<=19 or age>=100:
        years = 'лет'
    else:
        last = age%10
        match last:
            case 1:
                years = 'год'
            case 2 | 3 | 4:
                years = 'года'
            case 5|6|7|8|9|0:
                years = 'лет'
    print('Вам',age, years)
function[10]=f10

def f11():
    x = f_input(type=float,string='Введите вещественное число')
    print('Его абсолютная величина: ',abs(x))
function[11]=f11

def f12():
    a = f_input(type=int,string='Введите первое целое число')
    b = f_input(type=int,string='Введите второе целое число')
    c = f_input(type=int,string='Введите третье целое число')
    num = [a,b,c]
    zero_chet = False
    print('Четные числа:')
    for n in num:
        if n%2==0:
            zero_chet = True
            print(n)
    if zero_chet == False:
        print('отсутсвуют')
function[12]=f12

def f13():
    print('Подсказка, какую одежду надеть.')
    t = f_input(type=int,string='Введите температуру',key=lambda x: x>=-90 and x<=60,errStr='Температура должна быть в пределах от -90 до 60 градусов')
    rain_bool = False
    wind_hard = False
    if t>0:
        rain = f_input(string='Идет ли дождь? (Да/Нет)',key= lambda x: x.lower()in('да','нет'),errStr='Только Да или Нет')
        rain_bool = rain.lower()=='да'
        wind = f_input(type=float,string='Введите скорость ветра',key=lambda x: x>=0,errStr='Скорость ветра должна быть положительным числом')
        wind_hard = wind>=5
    if t <=-10:
        print('Советую одеться как можно теплее: зимняя обувь, пуховик, шарф, и не забудьте про шапку.')
        return
    elif t<=0:
        print('Будет холодно, советую одеться потеплее.')
        return
    else:
        if t<=10:
            if wind_hard:
                if rain_bool:
                    print('Советую надеть ветровку с капюшоном и плотные штаны, потому что ветер с дождем будут сильными, зонт не поможет.')
                    return
                else:
                    print('Советую надеть ветровку и плотные штаны, потому что ветер будет сильным.')
                    return
            else:
                if rain_bool:
                    print('Возьмите с собой зонт и наденьте осеннюю одежду.')
                    return
                else:
                    print('Оденьтесь по-осеннему.')
                    return
        elif t<=20:
            if wind_hard:
                if rain_bool:
                    print('Зонт не поможет, поэтому наденьте что-нибудь от ветра.')
                    return
                else:
                    print('Советую взять с собой ветровку.')
                    return
            else:
                if rain_bool:
                    print('Возьмите с собой зонт, можете взять еще кофточку.')
                    return
                else:
                    print('Возьмите с собой кофту.')
                    return
        elif t>20:
            if wind_hard:
                if rain_bool:
                    print('Возьмите с собой плащ от дождя, ведь зонт не поможет.')
                    return
                else:
                    print('Можете идти по-летнему.')
                    return
            else:
                if rain_bool:
                    print('Возьмите с собой зонт. Одеться можете по-летнему.')
                    return
                else:
                    print('Наденьте легкую одежду, ведь может быть жарковато.')
                    return
function[13]=f13

def f14():
    print('''Программа находит значение функции y(x), где
                    | -1, при x<-1
          y    =    | x, при x>-1
                    | 1, при x=-1''')
    x = f_input(type=float,string='Введите значение x')
    if x<-1:
        print(f'y({x}) = -1')
    elif x>-1:
        print(f'y({x}) = {x}')
    elif x==-1:
        print(f'y({x}) = 1')
function[14]=f14

def f15():
    print('''Программа находит значение функции f(x), где
                    | 0, при x<0
          f    =    | x, при 0<=x<=1
                    | x², при x>1''')
    x = f_input(type=float,string='Введите значение x')
    if x<0:
        print(f'f({x}) = 0')
    elif x>1:
        print(f'f({x}) = {x**2}')
    elif x>=0 and x<=1:
        print(f'f({x}) = {x}')
function[15]=f15

def f16():
    x1 = f_input(type=float,string='Введите первое вещественное число')
    x2 = f_input(type=float,string='Введите второе вещественное число')
    x3 = f_input(type=float,string='Введите третье вещественное число')
    print('Максимальное число: ', max(x1,x2,x3))
function[16]=f16

def f17():
    time_green = f_input(type=int,string='Введите время горения зеленого сигнала в минутах: ',key=lambda x: x>0,errStr='Время горения зеленого сигнала должно быть положительным числом')
    time_red = f_input(type=int,string='Введите время горения красного сигнала в минутах: ',key=lambda x: x>0,errStr='Время горения красного сигнала должно быть положительным числом')
    time = f_input(type=int,string='Какая по номеру минута идет с начала часа?: ',key=lambda x: x>=0 and x<60,errStr='В часе всего 60 минут, введите число от 0 до 59')
    if time%(time_green+time_red)>0 and time%(time_green+time_red)<=time_green:
        print('Горит зеленый сигнал.')
    else:
        print('Горит красный сигнал.')
function[17]=f17

def f18():
    x = f_input(type=int,string='Введите шестизначное число: ', key = lambda x: 100000 <= x <= 999999, errStr='Введите шестизначное число')
    x = str(x)
    if int(x[0])+int(x[1])+int(x[2])==int(x[3])+int(x[4])+int(x[5]):
        print('Ваше число счастливое!')
    else:
        print('Ваше число не счастливое(')
function[18]=f18

def f19():
    year = f_input(type=int,string='Введите год: ',key=lambda x: x>0,errStr='Год должен быть положительным числом')
    if year%100==0:
        if year%400==0:
            print('Этот год високосный.')
        else:
            print('Этот год не високосный.')
    else:
        if year%4==0:
            print('Этот год високосный.')
        else:
            print('Этот год не високосный.')
function[19]=f19

def f20():
    day = f_input(type=int,string='Введите день года: ',key=lambda x: x>=1 and x<=366,errStr='Некорректный день года')
    match day%7:
        case 0:
            print('Воскресенье.')
        case 1:
            print('Понедельник.')
        case 2:
            print('Вторник.')
        case 3:
            print('Среда.')
        case 4:
            print('Четверг.')
        case 5:
            print('Пятница.')
        case 6:
            print('Суббота.')
function[20]=f20

def main()->None:
    while True:
        func = f_input(type=int,\
                    string='Введите номер задания (1-20) или 0 для возврата в меню: ',\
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