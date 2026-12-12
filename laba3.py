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

def devision(arg1: float,arg2: float)->float:
    if arg2==0:
        return float('NaN')
    return arg1/arg2

def f_log(ard:float)->float:
    if ard<=0:
        return float('NaN')
    return log(ard)

def f1():
    print('''Программа находит значение выражения: 
    k = ln | (y - √|x|) * (x - y / (z + x² / 4)) |''')
    x = f_input(type=float,string='Введите значение x:')
    y = f_input(type=float,string='Введите значение y:')
    z = f_input(type=float,string='Введите значение z:')
    try:
        k = f_log(abs((y - sqrt(abs(x))) * (x - devision(y , z + devision(pow(x,2) , 4)))))
        if not isnan(k):
            print(f'Значение выражения: {k}')
        else:
            print('Значение не является числом r')
    except:
         print('Error: Значение не является числом')
function[1]=f1

def f2():
    print('''Программа находит значение выражения: 
    d = ( 2cos(x-pi/6) ) / ( 1/2+sin²(y) + ( |y-x| ) / 3)''')
    x = f_input(type=float,string='Введите значение x:')
    y = f_input(type=float,string='Введите значение y:')
    try:
        d = devision(2*cos(x-pi/6),(1/2 + pow(sin(y),2)+ abs(y-x)/3))
        if not isnan(d):
            print(f'Значение выражения: {d}')
        else:
            print('Значение не является числом')
    except:
        print('Error: Значение не является числом')
function[2]=f2

def f3():
    print('''Программа находит значение выражения: 
    w = ( x/y * (z+x) * e^|x-y| + ln(1+e) ) / ( sin²(y) - (sin(x)*sin(y))² )''')
    x = f_input(type=float,string='Введите значение x:')
    y = f_input(type=float,string='Введите значение y:')
    z = f_input(type=float,string='Введите значение z:')
    try:
        w =  devision( devision(x,y)*(z+x)*pow(e,abs(x-y))+log(1+e) ,pow(sin(y),2)-pow(sin(x)*sin(y),2))
        if not isnan(w):
            print(f'Значение выражения: {w}\n')
        else:
            print('Значение не является числом')
    except:
        print('Error: Значение не является числом')
function[3]=f3

def f4():
    print('''Программа находит значение выражения: 
    b = ( 3 + e^(y-1) )/( 1 + x² * |y - tg(z)| )''')
    x = f_input(type=float,string='Введите значение x:')
    y = f_input(type=float,string='Введите значение y:')
    z = f_input(type=float,string='Введите значение z:')
    try:
        b = devision(3 + pow(e, y-1),1+pow(x,2)*abs(y - tan(z)))
        if not isnan(b):
            print(f'Значение выражения: {b}')
        else:
            print('Значение не является числом')
    except:
        print('Error: Значение не является числом')
function[4]=f4

def f5():
    print('''Программа нахоидт значение системы выражений:
        | ✓(|a*b|) + 2*c, a*b<-2
    p = | a³ + b² - c², -2<=a*b<=2
        | a^c - b, a*b>2''')
    a = f_input(type=float,string='Введите значение a:')
    b = f_input(type=float,string='Введите значение b:')
    c = f_input(type=float,string='Введите значение c:')
    try:
        if a*b<-2:
            print(f'Значение выражения: {sqrt(abs(a*b))+2*c}')
        elif a*b>=-2 and a*b<=2:
            print(f'Значение выражения: {pow(a,3)+pow(b,2)-pow(c,2)}')
        elif a*b>2:
            print(f'Значение выражения: {pow(a,c)-b}')
    except:
        print('Error: Значение не является числом')
function[5]=f5

def f6():
    print('''Программа нахоидт значение системы выражений:
        | arctg(x+|y|), x<y
    h = | arctg(|x|+y), x>y
        | (x+y)², x=y''')
    x = f_input(type=float,string='Введите значение x:')
    y = f_input(type=float,string='Введите значение y:')
    try:
        if x<y:
            print(f'Значение выражения: {atan(x+abs(y))}')
        elif x>y:
            print(f'Значение выражения: {atan(abs(x)+y)}')
        elif x==y:
            print(f'Значение выражения: {pow(x+y,2)}')
    except:
        print('Error: Значение не является числом')
function[6]=f6

def f7():
    print('''Программа нахоидт значение системы выражений:
        | ln(x/y)+(x²+y)³, x/y>0
    h = | ln|x/y|+(x²+y)³, x/y<0
        | (x²+y)³, y≠0, x=0
        | 0, y=0''')
    x = f_input(type=float,string='Введите значение x:')
    y = f_input(type=float,string='Введите значение y:')
    if y==0:
        print(f'Значение выражения: {0}')
    elif x==0 and y!=0:
        print(f'Значение выражения: {pow(pow(x,2)+y,3)}')
    elif x/y>0:
        print(f'Значение выражения: {log(x/y)+pow(pow(x,2)+y,3)}')
    elif x/y<0:
        print(f'Значение выражения: {log(abs(x/y))+pow(pow(x,2)+y,3)}')
function[7]=f7

def f8():
    print('''Программа нахоидт значение системы выражений:
        | sin(x+y)+2(x+y)², x-y>=0
    b = | sin(x-y)+(x-y)³, x-y<0
        | x² + ✓|y|, y≠0, x=0
        | 0, y=0''')
    x = f_input(type=float,string='Введите значение x:')
    y = f_input(type=float,string='Введите значение y:')
    if y==0:
        print(f'Значение выражения: {0}')
    elif x==0 and y!=0:
        print(f'Значение выражения: {pow(x,2)+sqrt(abs(y))}')
    elif x-y>=0:
        print(f'Значение выражения: {sin(x+y)+2*pow(x+y,2)}')
    elif x-y<0:
        print(f'Значение выражения: {sin(x-y)+pow(x-y,3)}')
function[8]=f8

def main()->None:
    while True:
        func = f_input(type=int,\
                    string='Введите номер задания (1-8) или 0 для возврата в меню: ',\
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