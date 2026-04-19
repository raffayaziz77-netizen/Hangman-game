import hangman_words #type: ignore
from ascii_art_for_hangman import logo,stages #type: ignore
import random
#choosing a random word from list.  	

chosen_word=random.choice(hangman_words.word_list)

#just for testing
#print(f'Pssst, the solution is {chosen_word}.')

print(logo)
lives=6
#displays the number of blanks in the word to be guessed
display=[]
for _ in chosen_word: #can also be written like this for _ in range(len(chosen_word)):
    display+="_"

#this allows the game to loop until end_of_game becomes true(i.e game ends).
end_of_game=False
while not end_of_game:
#takes the guess from user and turns it in lower case
    guess=input("guess a letter: ").lower()

    if guess in display:
         print(f"you have alreay guessed {guess}")
         
#it displays the word in the place of blank if guessed rgihtly by the user
    for position in range(len(chosen_word)):
        word=chosen_word[position]
        #(this shows what is happening in background)
        #print(f"current position: {position}\ncurrent letter: {word}\ncurrent guess: {guess}")
        if guess == word:           
            display[position]= word
    if guess not in chosen_word:
         print(f"{guess} not in the word")
         lives-=1
#Join all the elements in the list and turn it into a String.         
    print(f"{' '.join(display)}")
#if display dosent have anymore "_" it turns the end_of_game to true
    if "_"not in display:
        end_of_game=True
        print("you win!")
    if lives == 0:
            print("you lose!")
            end_of_game=True
    print(stages[lives])        

print(f"The word was {chosen_word}")


