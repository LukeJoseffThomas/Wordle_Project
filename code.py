import random

# Sample word list (you can expand this)
WORDS = ["apple", "grape", "peach", "melon", "berry"]

def play_wordle():
    # Pick a random word
    correct_word = random.choice(WORDS)
    max_attempts = 6
    attempts = 0

    print("Welcome to Wordle!")
    print("You have 6 guesses to find the correct 5-letter word.\n")

    while attempts < max_attempts:
        guess = input(f"Attempt {attempts+1}/{max_attempts}: ").lower()

        # Validate guess length
        if len(guess) != len(correct_word):
            print(f"Word must be {len(correct_word)} letters long.\n")
            continue

        attempts += 1

        # Check win condition
        if guess == correct_word:
            print(f"🎉 Correct! You guessed the word in {attempts} attempts.")
            return

        # Give feedback (like Wordle: correct letter in correct place = 🟩, correct letter wrong place = 🟨, not in word = ⬛)
        feedback = ""
        for i, letter in enumerate(guess):
            if letter == correct_word[i]:
                feedback += "🟩"
            elif letter in correct_word:
                feedback += "🟨"
            else:
                feedback += "⬛"
        print(feedback + "\n")

    print(f"❌ Game Over! The correct word was '{correct_word}'.")
    

# Run the game
if __name__ == "__main__":
    play_wordle()
