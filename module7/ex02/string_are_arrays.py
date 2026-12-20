
import sys

lis = sys.argv

if len(lis) != 2:
    print('none')
else:
    found = False

    for char in lis[1]:
        if char == 'z':
            print('z', end='')
            found = True

    if not found:
        print('none')
    else:
        print()
