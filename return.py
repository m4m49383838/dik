# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 20:23:47 2026

@author: PC123
"""

num1 = float(input("عدد اول را وارد کنید:"))
operator = input("عملگرد  را وارد کنید")
num2 = float(input("عدد دوم"))def rectangle_area(length , width):
    return length * width
res = rectangle_area (6,8)
print(res)

def number_even(number):
    if number %2 ==0:
        return "enan"
    else:
        return"odd"
resalt = number_even(int(input("nummmm")))
print(resalt)


def avrag_sum (number1 , number2 , number3):
    res1 = number1+number2+number3/3
    return res1
num1 = int(input("adad1")) 
num2 = int(input("adad2"))
num3 = int(input("adad3"))
avr = avrag_sum(num1, num2, num3) 
print(avr)    


   
def calculator (a, b, operator):
    if operator == "+":
        return a + b 
    elif operator == "-":
        return a - b
    elif operator =="*":
        return a * b
    elif operator == "/":
        return a / b 
    else:
        return "عملگرد نامعتبر است"
resnlt = calculator(num1,num2, operator)
print("نتیجه", resnlt )




