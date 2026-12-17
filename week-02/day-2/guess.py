secret = 7

# Ask "Guess: " over and over until they get it right.
# After each wrong guess print "Too low" or "Too high".
# When correct: "Correct! It took 3 guesses."   (count every guess)

secret = 7
count = 0
while True:
  guess =int(input("Guess: "))
  count += 1             

  if guess < secret :
      print("Too low")
  elif guess > secret :
      print("Too high")
  else :
      print(f"Correct! It took {count} guesses." )
      break
        
