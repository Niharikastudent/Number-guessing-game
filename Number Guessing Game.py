import random
secret_number=random.randint(1,49)
random_number=int(input("Enter a number between 1 and 49: "))
while secret_number!=random_number:
    if random_number<1 or random_number>49:
        print("invalid input")
    elif random_number<secret_number:
        print("Your guess is too low")
    else:
        print("Your guess is too high")
    random_number=int(input("Enter a number between 1 and 49: "))
print("you guessed correctly")










