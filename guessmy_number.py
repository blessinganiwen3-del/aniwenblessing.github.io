# Author: Aniwen Blessing

secret_word = "blessing"
guess_count = 0 

#Generate initial hint using a loop
initial_hint = []
for _ in range(len(secret_word)):
    initial_hint.append('_')
print("Welcome to the word guessing game!.")
print("Your hint is:{'-' * len(secret_word)}")

while True:
    guess = input("\nWhat is your guess?") .strip().lower()
    guess_count +=1
    
    #Check if the guess has the same numbers of letters
    if len(guess) != len(secret_word):
        print("sorry the guess must have to be the same number of letters the secret word.")
        continue
    
    #check if guess is correct
    if guess == secret_word.lower():
        print("Congratulations! you guessed it!.")
        print(f"It took you {guess_count} guesses.")
        break
    
    #Generate hint: lowercase letters correct letter wrong position = lower case, else hint =[]
    hint=[]
    for i in range(len(secret_word)):
        if guess[i] == secret_word[i]:
            hint.append(guess[i].upper())
        elif guess[i] in secret_word:
             hint.append(guess[i].lower())
        else:
            hint.append('_')
            
    print(f"Your hint is: {' '.join(hint)}")
            
        
        
    
    
