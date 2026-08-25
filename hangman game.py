import random
print("Hangman Game")
categories = {
    "Animals": ["Lion", "Tiger", "Elephant", "Giraffe", "Zebra"],
    "Plants": ["Rose", "Tulip", "Sunflower", "Daisy", "Lily"],
    "Foods": ["Pizza", "Burger", "Pasta", "Sushi", "Salad"],
    "Countries": ["Indonesia", "Canada", "India", "Australia", "Germany"],
    "Sports": ["Soccer", "Basketball", "Tennis", "Cricket", "Baseball"]
}
def game(category):
    word = random.choice(categories[category]).lower()
    guessed_letters = []
    attempts = 6
    print("\nCategory:", category)
    print("Word to guess: " + "_ " * len(word))
    
    while attempts > 0:
        guess = input("Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        guessed_letters.append(guess)
        
        if guess in word:
            print("Good guess!")
        else:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")
        
        display_word = ''.join([letter if letter in guessed_letters else '_' for letter in word])
        print("Word to guess: " + ' '.join(display_word))
        
        if '_' not in display_word:
            print("Congratulations! You've guessed the word:", word)
            play_again = input("Do you want to play again? (yes/no): ").lower()
            if play_again == "yes":
                select_category = input("Select a category (Animals, Plants, Foods, Countries, Sports): ").title()        
                while select_category not in categories:
                    print("Please select a valid category.")
                    select_category = input("Select a category (Animals, Plants, Foods, Countries, Sports): ").title()
                if select_category in categories:
                    game(select_category)
            else: 
                print("Thanks for playing!")
                break        
    else:
        print("Game over! The word was:", word)
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again == "yes":
            select_category = input("Select a category (Animals, Plants, Foods, Countries, Sports): ").title()        
            while select_category not in categories:
                print("Please select a valid category.")
                select_category = input("Select a category (Animals, Plants, Foods, Countries, Sports): ").title()
            if select_category in categories:
                game(select_category)
        else:
            print("Thanks for playing!")

select_category = input("Select a category (Animals, Plants, Foods, Countries, Sports): ").title()        
while select_category not in categories:
    print("Please select a valid category.")
    select_category = input("Select a category (Animals, Plants, Foods, Countries, Sports): ").title()
if select_category in categories:
    game(select_category)    