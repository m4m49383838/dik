# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 19:10:30 2026

@author: PC123



#سوال 1


a = int(input("enter your namber "))
if a  %2 == 0:
    print("even")
else: 
    print("odd")
    
    
#سوال2


a = int(input("enter your nomre"))
if a <10:
   print("خیلی بده")
elif a <= 15:
   print("خوبه نیاز ب تلاش بیشتر")     
elif a <= 20:
    print("عالی ترین")
    
    
    #سوال 3
n = []
for a in range(1,50):
    if a %2==0:
        n.append(a)
 """       
      
        #سوال چهار 
cunt = 0
for a in  range(1,100):
    cunt +=a
    
print(cunt)

#سوال پنج

for a in range(1,21):
    if a ==13:
        break
    print(a)
    
#سوال شیش

#یک رمز عبور طراحی کن بعد اگر رمز عبور درس بود بگه الس اگر بیشتر از پنج بار شد بگو دسترسی قطع شد
p= "4556"
for n in range(5):
    n = input("رمز خود را وارد کنید")
    if n =="4556"  :
        break
        print("میتونید وارد شید")
    else:
        print("دسترسی نداری نمیتونی")
        













            
        
