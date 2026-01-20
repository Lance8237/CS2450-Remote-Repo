import random

def GuessAge():
    print("Hello, I am going to try and guess your age")
    name = input("What is your name?")   

    while True:
        age = random.randint(15,30)
        answer = input("Is " + str(age) + " your age? y/n")

        if answer == "y":
            print(name + " is " + str(age) + " years old.")
            break
        else:
            print("Rats")

GuessAge()
