import random

secret_number = random.randint(1, 100)
user_guess = -1
guesses = 0
MAX_ATTEMPTS = 10

print("=== NUMBER GUESSING GAME ===")
print(f"1 se 100 ke beech ka number guess karo! ({MAX_ATTEMPTS} chances)")

while user_guess != secret_number:
    guesses += 1
    
    if guesses > MAX_ATTEMPTS:
        print(f"\n😢 Game Over! Number tha: {secret_number}")
        break
    
    try:
        user_guess = int(input(f"\nGuess ({guesses}/{MAX_ATTEMPTS}): "))
    except ValueError:
        print("Sirf number daalo!")
        guesses -= 1
        continue
    
    if user_guess < 1 or user_guess > 100:
        print("1 se 100 ke beech daalo!")
        guesses -= 1
    elif user_guess < secret_number:
        print("⬆️  Aur upar!")
    elif user_guess > secret_number:
        print("⬇️  Aur neeche!")
    else:
        print(f"\n🎉 Sahi! {secret_number} guess kiya {guesses} attempts mein!")