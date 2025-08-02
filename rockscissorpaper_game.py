import random
options=["rock","paper","scissor"]
computer=random.choice(options)
players=None
player=input("enter you choice either rock,paper,scissor:")
print(f"the answer is {computer}")
if player== computer:
    print("yayyyy!!! you won")
else:
    print("you lost")
