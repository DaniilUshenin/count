#Строки и обработка с помощью count
a = 'abcabc'
aa = 'aabaa'
b = ''
c = ['1','2','1']
print(a.count('a'))
print(aa.count('aba'))
print(b.count('b'))
print(b.count(''))
print(c.count('1'))


print()


def count(string,word):
    if word == '' and string == '': # Частный случай
        return 1
    stroka = ''
    for i in string:           # Блок склейки списков в строку
        if isinstance(i,str):
            stroka = stroka + i
                               # Основной блок для строк
    k = 0                      # Счетчик вхождений
    n = 0                      # Серия подходящих букв подряд
    l = len(word)            #l - переменная, длина искомой комбинации
    for i in stroka:
        if i == word[n]:
            n += 1
        elif i != word[n]:
            n = 0
            if i == word[n]:
                n += 1
        if n == l:
            k +=1
            n = 0
    return k
print(count(a,'a'))
print(count(aa,'aba'))
print(count(b,'b'))
print(count(b,''))
print(count(c,'1'))