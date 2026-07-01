Lives = 5

while True:
    number = int(input("Guess a number between 1 and 30: "))
    if number == 18:
        print(f"Excellent, You guessed it in {Lives} Lives")
        break
    elif number < 18:
        Lives = Lives - 1
        if Lives == 0:
            print("Game Over, The number right is 18")
            break
        print(f"Too low,you have {Lives} lives, try a big number")
    else:
        Lives = Lives - 1
        if Lives == 0:
            print("Game Over, The number right is 18")
            break
        print(f"Too high, you have {Lives} lives, try a small number")