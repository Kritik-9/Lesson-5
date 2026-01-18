score = 0
ans1 = int(input("What is 5*3:"))
if ans1 == 15:
    score=score+1
    print("You're correct!")
else:
    print("You're incorrect!")
ans2 = int(input("What is 5**3:"))
if ans2 == 125:
    score=score+1
    print("You're correct!")
else:
    print("You're incorrect!")
ans3 = int(input("What is 101-74:"))
if ans3 == 27:
    score=score+1
    print("You're correct!")
else:
    print("You're incorrect!")
ans4 = int(input("What is 64-32:"))
if ans4 == 32:
    score=score+1
    print("You're correct!")
else:
    print("You're incorrect!")
ans5 = int(input("What is 25**2:"))
if ans5 == 625:
    score=score+1
    print("You're correct!")
else:
    print("You're incorrect!")
print(f"Your final score is {score}!")