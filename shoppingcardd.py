menu={"chocolate":20,
      "milkybar":200,
      "chilli pepper":40


}
cart=[]
total=0
for keys,value in menu.items():
    print(f"{keys}:{value:.2f}")
print("------MENU------------")
while True: 
 food=(input("what you want to enter else (q to quit)")).lower()
 if food == "q":
    break
 elif menu.get(food) is not None:
    cart.append(food)
 print (cart)
for food in cart:

 print(f"your items bought is {food}:{menu.get(food)}")
 total=total+menu.get(food)
print (total)



   





