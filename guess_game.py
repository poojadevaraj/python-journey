from xml.dom.minidom import ProcessingInstruction

guess_count = 0
guess_limit = 3
secret_guess = 9
while guess_count < guess_limit:
    guess = int(input('Guess: '))
    guess_count += 1
    if guess == secret_guess:
        print("You Won!")
        break
else:
    print("You Lose!")