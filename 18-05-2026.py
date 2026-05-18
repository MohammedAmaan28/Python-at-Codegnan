#check weather the number is positive or negitive
'''num= int(input())
if num >-1:
 else :
    print("Negitive number")'''

    
#check weather the person is eligible for vote or not.
"""age = int(input())
if age>=18:
    print(" Eligible for vote")
else:
    print(" Not eligible for vote ")"""

# find weather the number is even or odd .
'''number = int(input())
if number%2==0:
    print("even number")
else:
    print(" ODD nunber")'''
 #another type  
'''num=int(input())
if num%2:
    print("odd")
else:
    print("EVEN")'''
    

# check if a number is divisible with 3 or not.

'''num=int(input())
if num%3:
    print("not Divisible by 3  ")
else:
    print("Divisible by 3")'''
        
#check the number is divisible with 3 and 5.
'''num=int(input())
if num%3 and num%5==0:
    print('FIZZ BUZZ')
else:
    print("BUZZ")

num=int(input())
if num==0:
    print("zero")

#first - if --> elif-- else (sequense)'''

#check number is positive , negitive , or zero

'''num= int(input())
if num>0:
    print("positive number")
elif num<0:
    print("negitive number")
else:
    print(" zero ")'''
# check the number is divisible with 3 ,5 3+5.

'''num=int(input())
if num%3==0 and num%5==0:
    print("FIZZBUZZ")
elif num%3==0:
    print("FIZZ")
elif num%5==0:
    print("BUZZ")
else:
    print("INVALID") '''
# check weather the number is +ve even,+ve odd,-ve even , -ve odd. ( consider 0 as positive even)
'''
num= int(input())
if num%2==0 and num>=0:
    print("positive even")
elif num%2==0 and num<0:
    print(" negitive even")
elif num%2==1 and num>0:
    print(" positive odd")
elif num%2==1 and num<0:
    print(" negitive ODD")
else :
    print(" invalid")
        '''

#nested_if: a if else starement contains another if else statement.
''' syntax:
       if condition1:
           if condition2:
               #block1
            else:
                #block2
        else:
            #block 3 of code '''
n=int(input())
if n>=0:
    if n%2==0:
        print("+ve even")
    else:
        print(" +ve ODD")
else:
    if n%2==0:
        print("-ve even")
    else:
        print("-ve odd")
            

                


