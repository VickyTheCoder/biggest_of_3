n1 = int(input('Enter any integer:'))
n2 = int(input('Enter any integer:'))
n3 = int(input('Enter any integer:'))

if n1 >= n2 and n1 >= n3:
    print(n1, 'is the biggest')
    exit()
if n2 >= n1 and n2 >= n3:
    print(n2, 'is the biggest')
    exit()
if n3 >= n2 and n3 >= n1:
    print(n3, 'is the biggest')

