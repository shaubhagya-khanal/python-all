import random
high_value=100
low_value=0
number=random.randint(low_value ,high_value)
totalguess=0
#guesses=[]
print("select the number from 0 to 100")
while True:
    guess=int(input("enter the valid numbers:"))
    
 
    if guess > high_value or guess < low_value:
        print("its invalid enter the number between the range")
        print(f"enter the number between{low_value} and {high_value}")
        continue
    totalguess+=1
    if guess > number:
           print("value you entered is too high")
    elif guess<number :
           print("its too low")
    else:
          print(f"the correct answer is {number}")
          print(f"you made correct after {totalguess} times!!!!")
          break
    
   
   






