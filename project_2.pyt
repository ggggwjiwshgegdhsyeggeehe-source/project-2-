import random
print("🎲 Welcome to the number guessing Game ")
secret_number = random.randint(1,10)
attempt = 0
while True:
    guess = input("Enter a number between 1 and 10 : ")
    guess = int(guess)
    attempt+=1
    if guess == secret_number :
        print("🥳 correct you guessed the number in ",attempt,"tries ")
        break
    elif guess > secret_number :
        print("Too High 😒 ,Try Agin")
    elif guess < secret_number :
        print("Too Low 😒 ,Try Agin")