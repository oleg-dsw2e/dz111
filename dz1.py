n = int(input())
for i in range(n+1):
        print("*" * i)





#2
n = int(input())
for i in range(1,8):
    for j in range(i):
        print("*",end=" ")
    print()
#3
n = int(input())
for i in range(n):
    print('  ' * i, end='')
    print('* ' * (n - i))
#4
size = 7
n = int(input())
for i in range(size):
    print(' ' * (size - i - 1) + '*' * (1 * i + 1))
#5

n =int(input())
for i in range(n, 0, -1):
    print('  ' * (n - i) + '* ' * (2 * i - 1))
for i in range(2, n + 1):
    print('  ' * (n - i) + '* ' * (2 * i - 1))
#6
n = int(input())

for i in range(1, n + 1):
     left_stars = '* ' * i
     spaces = '  ' * (2 * (n - i))
     right_stars = '* ' * i
     print(left_stars + spaces + right_stars)
for i in range(n - 1, 0, -1):
     left_stars = '* ' * i
     spaces = '  ' * (2 * (n - i))
     right_stars = '* ' * i
     print(left_stars + spaces + right_stars)
#7
n = int(input())

for i in range(n):
    spaces = ' ' * (n - i - 1)
    stars = '*' * (2 * i + 1)
    print(spaces + stars)

 for i in range(n - 2, -1, -1):
     spaces = ' ' * (n - i - 1)
     stars = '*' * (2 * i + 1)
     print(spaces + stars)