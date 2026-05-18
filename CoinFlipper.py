#make a program that flips a coin but try to make it as fair as possible



import random


firstans = input("flip a coin?: Y/N ")

results = ["heads", "tails"]

random_result = random.choice(results)

#figure this out just fill it what you want to be proscess wise dont worry about how its done

if firstans == "y":
    print(random_result)
else:
    print("Goodbye!")



