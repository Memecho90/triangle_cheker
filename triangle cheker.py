print('=======================')
print('    triangle cheker    ')
print('=======================')
a = int(input('please enter side a:'))
b = int(input('please enter side b:'))
c = int(input('please enter side c:'))
if a + b > c and a + c > b and b + c > a:
        print('this is a triangle')
else:
    print('this is not a triangle')
