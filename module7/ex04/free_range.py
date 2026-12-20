import sys

lis = sys.argv

if len(lis) != 3:
    print('none')
else:
    start = int(lis[1])
    end = int(lis[2])

    result = list(range(start, end + 1))

    print(result)