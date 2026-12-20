import sys

lis = sys.argv

if len(lis) < 2:
    print("none")
else:
    for i in lis[1:]:
        if i.find("ism") != len(i) - 3:
            print(i + "ism")