#!/usr/bin/env python3
import sys
lis=sys.argv
def downcase_it(in_user):
    return(in_user.swapcase())
    
    
if len(lis) < 2:
    print("none")
else:   
    for i in lis[1::]:
        print(downcase_it(i))
