
import sys

lis = sys.argv

if len(lis) == 2:
    word = input("What was the parameter? ")

    if word == lis[1]:
        print("Good job!")
    else:
        print("Nope, sorry...")
else:
    print("none")
