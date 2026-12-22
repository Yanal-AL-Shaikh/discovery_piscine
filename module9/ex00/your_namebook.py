#!/usr/bin/env python3
name=[]
def array_of_names(par1) :
    for firsr_name, last_name in par1.items():
        name.append(firsr_name.capitalize() + " " + last_name.capitalize())
    return name

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}
print(array_of_names(persons))
