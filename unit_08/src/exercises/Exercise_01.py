# Determine whether input retrieved from the user is valid.
# Return True if
#   - the word is 5 letters long
#   - the word only contains characters 
def validate_input(user_input):
  if user_input.isalpha():
    if len(user_input)==5:
      return True
    else:
      return False
  else:
    return False

# Get a valid input from the user and return this input.
# Should only return inputs that are valid.
# This should keep asking for input until a valid input is entered
def get_input():
  inputted_word = input("Please enter your 5 letter guess: ")
  check_validWord = validate_input(inputted_word)

  while check_validWord == False:
    print("You must enter a 5 letter word with no symbols or digits.")
    inputted_word = input("Please enter your 5 letter guess: ")
    check_validWord = validate_input (inputted_word)

  return inputted_word

# Test whether the guess entered by the user is the same as the secret word.
# Should return True if the word is completely correct otherwise return False
  
# Should print out the following for each of the letters as it checks them:

# G for any letter that is in the correct place in the word
# Y for any letter which is in the word but in an incorrect position
# * for any letter which is not in the word at all.
# For example, check_word("error", "steer") # returns False and prints out **YYG to the console
def check_word(secret_word, user_guess):
  user_guess = list(user_guess)
  secret_word = list(secret_word)

  checker = []
  for x in range (0, len(user_guess)):
    if user_guess[x] == secret_word[x]:
      checker.append("G")
    elif user_guess[x] in secret_word:
      checker.append("Y")
    else:
      checker.append("*")
  
  checks = ''.join(checker)
  print(checks)

  if user_guess != secret_word:
    return False
  elif user_guess == secret_word:
    return True

# Starts the game with a secret word passed as a parameter.
def start_game(secret_word):
  print("Welcome to Derble!")
  print("You have up to 6 attempts to guess the secret word!")

  running = False
  attempts = 0
  
  while not running:
    word = get_input() 
    game = check_word(secret_word,word)
    attempts += 1 
    if game == True:
      running = True
    elif attempts >=6:
        running = True
    else: 
        print(f"Incorrect! You have {6 - attempts} attempts remaining.")

  if game == True:
    print(f"Congrats! You took {attempts} attempts.")
  else:
    print(f"The correct word was \"{secret_word}\". Better luck next time.")




if __name__ == "__main__":
  start_game("error")
