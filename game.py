import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
human = int(input("What do you chose? type 0 for Rock, 1 for Paper, 2 for Scissors: "))
if human == 0:
    print("You chose rock")
    print(rock)
elif human == 1:
    print("You chose paper")
    print(paper)
elif human == 2:
    print("You chose scissors")
    print(scissors)

comp = random.randint(0, 2)
if comp == 0:
    print("Computer chose rock")
    print(rock)
    if human == 0:
        print("Tie!")
    elif human == 1:
        print("You win!")
    elif human == 2:
        print("You lose!")
elif comp == 1:
    print("Computer chose paper")
    print(paper)
    if human == 0:
        print("You lose!")
    elif human == 1:
        print("Tie!")
    elif human == 2:
        print("You win!")
elif comp == 2:
    print("Computer chose scissors")
    print(scissors)
    if human == 0:
        print("You win!")
    elif human == 1:
        print("You lose!")
    elif human == 2 and comp == 2:
        print("Tie!")
