import random

def GuessAge():
    print("Hello, I am going to try and guess your age")
    name = input("What is your name?")   

    while True:
        age = random.randint(0,100)
        answer = input(f"Is {age} your age? y/n")

        if answer == "y":
            print(f"{name} is {age} years old")
            break
        else:
            print("Rats")

GuessAge()
