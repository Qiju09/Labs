from operator import itemgetter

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

def isName(string):
    for i in string:
        if not(i.isalpha() or i.isdigit() or i == '-' or i==' '):
            return False
    return True

def f1():
    print('Программа выводит указанные имя и работу автора.\n')
    name = f_input(key=isName,string='Введите имя автора')
    name = name.title()
    book = f_input(string = 'Введите название романа')
    book = book.title()
    print(f'Писатель {name} — автор романа {book}.\n')
function[1]=f1

def f2():
    print('Программа выводит самое короткое и самое длинное из трех слов.\n')
    worlds = [[0,''] for _ in range(3)]
    for i in range(0,3):
        worlds[i][1]=f_input(string = f'Введите {i+1}-ое слово')
        worlds[i][0]=len(worlds[i][1])
    if worlds[0][0]==worlds[1][0]==worlds[2][0]:
        print('Все слова одинаковой длинны.')
        return
    else:
        worlds.sort(key=itemgetter(0),reverse=True)
        if worlds[1][0]==worlds[0][0]:
            print(f'Самых длинных слов два: {worlds[0][1]} и {worlds[1][1]}, самое короткое - {worlds[2][1]}.')
            return
        elif worlds[1][0]==worlds[2][0]:
            print(f'Самое длинное - {worlds[0][1]}, самых коротких слов два: {worlds[1][1]} и {worlds[2][1]}.')
            return
        else:
            print(f'Самое длинное слово - {worlds[0][1]}, самое короткое - {worlds[2][1]}.')
            return
function[2]=f2

def f3():
    print('Программа запрашивает строку и номер символа, который нужно вывести.')
    string = f_input(string = 'Введите строку')
    num = f_input(type=int,\
                string='Введите номер символа (начиная с 1)',\
                key = lambda x: x>0 and x<=len(string),\
                errStr='Такого номера нет в строке.')
    print(f'Выбранный символ - [ {string[num-1]} ]')
function[3]=f3

def f4():
    print('Эта программа выполняет опасный фокус с превращением!')
    string = 'информатика'
    print(f'Первоначальная строка: {string}')
    form = string[2:7]
    tick = string[-4:-1]
    print(f'Ииииии..... Первое слово - {form}! А за ним и второе - {tick}')
function[4]=f4

def f5():
    print('Программа составляет строку из заданного количества одинаковых символов.')
    simb = f_input(key=lambda x: len(x)==1,\
                    errStr='Введите один символ.',\
                    string='Введите символ, из которого составим строку')
    num = f_input(type=int,\
                    string='Введите, сколько раз повторить символ',\
                    key = lambda x: x>0,\
                    errStr='Число должно быть больше нуля.')
    string = simb*num
    print(f'Полученная строка - \"{string}\"')
function[5]=f5

def f6():
    print('Программа запрашивает строку и находит все вхождения')
    string = f_input(string = "Введите строку")
    char = f_input(key=lambda x: len(x)==1 and x.isalpha(),\
                    errStr='Введите одну букву.',\
                    string='Введите символ, число вхождений которого нужно найти')
    i = 0
    count = 0
    while i!=-1:
        i = string.find(char,i)
        if i!=-1:
            i+=1
            count+=1
    if count!=0:
        for j in string:
            if j==char:
                print(char,end='')
            else: print(' ',end='')
    print(f'\nЧисло вхождений: {count}')
function[6]=f6

def f7():
    print('Программа заменят во всех словах первую букву на большую.')
    string = f_input(string = 'Введите строку')
    isNewWorld = True
    newString = ''
    for i in range(0,len(string)):
        if string[i]==' ':
            isNewWorld = True
        elif isNewWorld and string[i].isalpha():
            newString+=string[i].upper()
            isNewWorld = False
            continue
        newString+=string[i]
    print(f'Получившаяся строка: {newString}')
function[7]= f7

def f8():
    print('Программа подсчитывает кол-во слов, начинающихся на выбранную букву.')
    string = f_input(string = 'Введите строку')
    char = f_input(key=lambda x: len(x)==1 and x.isalpha(),\
                        errStr='Введите одну букву.',\
                        string='Введите букву, с которой должны начинаться слова')
    newchar = char.lower()
    isNewWorld = True
    count = 0
    for i in range(0,len(string)):
        if string[i]==' ':
            isNewWorld = True
        elif isNewWorld and string[i].isalpha():
            if string[i].lower()==newchar:
                count+=1
            isNewWorld = False
    print(f'Количество слов, начинающихся на букву {char}: {count}')
function[8]= f8

def f9():
    print('Программа опеределяет кол-во предложений в строке.')
    string = f_input(string = 'Введите строку')
    end = {'.','!','?'}
    isNewWorld = True
    count = 0
    for i in range(0,len(string)):
        if not isNewWorld and string[i].isalpha():
            isNewWorld = True
        elif isNewWorld and string[i] in end:
            count+=1
            isNewWorld = False
    print(f'Количество предложений: {count}')
function[9]=f9

def f10():
    print('Программа исправляет написание \'жи\' и \'ши\'.')
    string = f_input(string = 'Введите строку')
    simb = {'ж','ш','Ж','Ш'}
    newString = ('' if not string else string[0]) 
    count = 0
    for i in range(1,len(string)):
        if string[i-1] in simb:
            if string[i]=='ы':
                newString+='и'
                count+=1
                continue
            elif string[i]=='Ы':
                newString+='И'
                count+=1
                continue
        newString+=string[i]
    print(f'Исправленная строка: {newString}\nКоличество ошибок: {count}.')
function[10]=f10

def f11():
    print('Программа проверяет предложение на полиндром.')
    string = f_input(string = 'Введите предложение (только буквы)',\
                     key = lambda x: all({(i.isalpha() or i.isspace()) for i in x}), \
                     errStr= 'Должны быть только буквы')
    newString = ''
    for i in string:
        if i.isalpha():
            newString+=i
    newString = newString.lower()
    if newString==newString[::-1]:
        print('Предложение является полиндромом.')
    else: print('Предложение не является полиндором.')
function[11]=f11

def f12():
    print('Программа выявляет, состоит ли строка только из букв или только из цифр.')
    string = f_input(string='Введите строку')
    if string.isalpha():
        print(f'Строка [{string}] состоит только из букв.')
    elif string.isdigit():
        print(f'Строка [{string}] состоит только из цифр.')
    else:
        print(f'Строка [{string}] не содержит только буквы или только цифры.')
function[12]=f12

def f13():
    print('Программа считает количество цифр в строке и их сумму.')
    string = f_input(string='Введите строку')
    count = 0
    sum = 0
    print('В строке содержатся цифры',end = '')
    for i in string:
        if i.isdigit():
            print(f' {i}',end='')
            count+=1
            sum+=int(i)
    print(f'\nКоличество цифр - {count}, их сумма - {sum}.')
function[13]=f13

def f14():
    print('Программа определяет количество гласных букв (только кирилица).')
    string = f_input(string = 'Введите строку')
    glasn = 'аоуыэеёиюя'
    count = 0
    for i in string:
        if glasn.find(i.lower())!=-1:
            count+=1
    print(f'Количество глассных букв: {count}')
function[14]=f14

def f15():
    print('Программа определяет количество букв.')
    string = f_input(string = 'Введите строку')
    count = 0
    for i in string:
        if i.isalpha():
            count+=1
    print(f'Количество букв: {count}')
function[15]=f15

def CaesarLat(simbCode,step):
    begin = 0
    end = 0
    if 65<=simbCode<=90:
        begin = 65
        end = 90
    elif 97<=simbCode<=122:
        begin = 97
        end = 122

    step_f=step%26
    code = simbCode-step_f
    if code<begin:
        code = (end+1)-(begin-code)
    return code

def CaesarRus(simbCode,step):
    begin = 0
    end = 0
    asciiYo = 0
    yo = 0
    code = simbCode
    if 1040<=simbCode<=1071 or simbCode==1025:
        asciiYo = 1025
        yo = ord('Е')+1
        if simbCode == asciiYo:
            code = yo
        else: code = simbCode+(1 if code>yo else 0)
        begin = 1040
        end = 1071+1
    elif 1072<=simbCode<=1103 or simbCode == 1105:
        asciiYo = 1105
        yo = ord('е')+1
        if simbCode == asciiYo:
            code = yo
        else: code = simbCode+(1 if code>yo else 0)
        begin = 1072
        end = 1103+1

    step_f = step%33
    code = code-step_f
    if code<begin:
        code = (end+1)-(begin-code)
    if code == yo:
        return asciiYo
    else:
        return code-(1 if code>yo else 0)

def CaesarCode(simbCode,step):
    if simbCode<1000:
        return CaesarLat(simbCode,step)
    else:
        return CaesarRus(simbCode,step)

def f16():
    print('Программа декодирует шифр Цезаря.')
    string = f_input(string='Введите строку')
    step = f_input(type= int,\
                    errStr='Введите положительное.',\
                    key=lambda x:x>=0,\
                    string='Введите смещение шифра')
    if step == 0:
        print(f'Декодированная строка: {string}.')
        return
    newString = ''
    for i in string:
        if i.isalpha():
            code = ord(i)
            newString+=chr(CaesarCode(code,step))
            continue
        newString+=i
    print(f'Декодированная строка: {newString}.')
function[16]=f16

def main()->None:
    while True:
        func = f_input(type=int,\
                    string='Введите номер задания (1-16) или 0 для возврата в меню: ',\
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