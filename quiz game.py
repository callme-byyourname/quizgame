# simple quiz game

import time
print("Welcome to Guessing The Lyrics Game!")
print("Let's see how much you know")
time.sleep(1)

score = 0

# question 1
print("\nQuestion 1: Which song includes the lyrics 'Just gonna stand there and watch me burn'?")
time.sleep(0.5)
print("A) Love the Way You Lie")
time.sleep(0.3)
print("B) The Monster")
time.sleep(0.3)
print("C) Mockingbird")
time.sleep(0.3)
print("D) Stay")

answer = input("Your answer: ").upper()
if answer == "A":
    print("Correct! That line is from 'Love the Way You Lie'.")
    score += 1
else:
    print("Wrong! The correct answer is A) Love the Way You Lie.")
time.sleep(1)

# question 2
print("\nQuestion 2: Which song includes the lyrics 'Is this the real life? Is this just fantasy'?")
time.sleep(1)
print("A) Don’t Stop Me Now")
time.sleep(0.3)
print("B) Bohemian Rhapsody")
time.sleep(0.3)
print("C) Killer Queen")
time.sleep(0.3)
print("D) Somebody to Love")

answer = input("Your answer: ").upper()
if answer == "B":
    print("Correct! That line is from 'Bohemian Rhapsody'.")
    score += 1
else:
    print("Wrong! The correct answer is B) Bohemian Rhapsody.")
    time.sleep(1)

# question 3
print("\nWhich song includes the lyrics 'I know we’ll never work, but I can’t let you go'?")
time.sleep(1)
print("A) We Belong Together")
time.sleep(0.3)
print("B) All I Want")
time.sleep(0.3)
print("C) Fix You")
time.sleep(0.3)
print("D) Never Work")

answer = input("Your answer: ").upper()
if answer == "B":
    print("Correct! That line is from 'All I Want'.")
    score += 1
else:
    print("Wrong! The correct answer is B) All I Want")
    time.sleep(1)

# question 4
print("\nWhich song includes the lyrics 'I see sparks fly whenever you smile'?")
time.sleep(1)
print("A) Love Story")
time.sleep(0.3)
print("B) You Belong With Me")
time.sleep(0.3)
print("C) Sparks Fly")
time.sleep(0.3)
print("D) Enchanted")

answer = input("Your answer: ").upper()
if answer == "C":
    print("Correct! That line is from 'Sparks Fly'.")
    score += 1
else:
    print("Wrong! The correct answer is C) Sparks Fly.")
    time.sleep(1)

# question 5
print("\nWhich song includes the lyrics 'I could hold you for a million years to make you feel my love'?")
time.sleep(1)
print("A) Thinking Out Loud")
time.sleep(0.3)
print("B) Make You Feel My Love")
time.sleep(0.3)
print("C) All of Me")
time.sleep(0.3)
print("D) Perfect")

answer = input("Your answer: ").upper()
if answer == "B":
    print("Correct! That line is from Make You Feel My Love.")
    score += 1
else:
    print("Wrong! The correct answer is B) Make You Feel My Love")
    time.sleep(1)

if score == 5:
    print("\nThat’s 100%! You’re officially a lyric legend!")
elif score >= 3:
    print("\nGreat job! You got some points! Your playlist approves!")
else:
    print("\nNice try! Looks like the songs won this round!")
