# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 20:38:03 2026

"""
ArithmeticError

for a in [1,2,3,4,5,6]:
    if a ==5:
        break
    print(a)
    
for a in [1,2,3,4,5]:
    if a ==2:
        continue
    print(a)
#کانتی ینی پریدن نمیشناسه عدد رو .

number = [1,2,3,4,5,6,7,8]
even_numbers = []
for number1 in number:
    
    if number1 %2 == 0:
        even_numbers.append(number1)
print(even_numbers)

n = []
for a in range(1,50):
    if a %2 == 0:
        n.append(a)

print(n)
m = [2,4,6,8]
nl =[]
for a  in m:
    nl.append(a ** 2)
    
print(nl)

my_list1 = [1,3,5,7,10,1999]
n_list  =[x *2 for x in my_list1]
print(n_list) 
ml = [2,3,4,5,6,7,10000]
ml2 =[n for n in ml if n%2 == 0]
print(ml2)                               
ml = [2,3, 4 ,5,6,7,3.14, 5.5, 1.5, 10]      
ml2 = [n for n in ml if type(n)==float]
print(ml2)                      

for a in range(10):
    for b in range(10):
        print(a * b , end ="\t")
    print()
names = ["ali", "sara","mohmad"]
for i ,j in enumerate(names):
    print(i, j)        
    
namel = ["maedeh", "ali","hasan"]
famili = ["aiz","mahmodi", "par"]
age = [28,15,88]
for d in zip(namel, famili, age):
    print(d)

namel = ["hoesein", "ali","hasan"]
age = [28,15,18]
my_dict = dict(zip (namel, age)) 
print(my_dict)   
        
        
            



