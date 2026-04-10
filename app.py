import random
# while True:

#     choice = input('ROll the dice (y/n)').lower()
#     roll_times = int(input('how much time do you want to roll'))

#     for _ in range(roll_times):

#         if choice == 'y':


#             dice1 = random.randint(1,6)
#             dice2 = random.randint(1,6)
#             print(f'({dice1}, {dice2})')


#         elif choice == 'n':
#             print('thank you for playing')

#         else:
#          (print('invaild choice'))


import random

# guessed_num = random.randint(1,100)

# print(guessed_num)
# while True:
#     try:
#         guess = int(input('Guess the number between 1 and 100'))
#         if guess == guessed_num:
#             print('you got it right')
#             break
#         elif guess < guessed_num:
#             print('too low')
#         else:
#             print('too high')
#     except ValueError:
#         print('please enter a value number')

choices = ('r', 's', 'p')


def get_user_choice():
    while True:
        make_choice = input('please make a choice (r/p/s): ').lower()

        if make_choice in choices:
            return make_choice
        else:
            print('invalid choice')


def display_choices(user, computer):
    print(f'You chose: {user}')
    print(f'Computer chose: {computer}')


def winner(user, computer):
    if user == computer:
        print('It\'s a tie!')
    elif (
            (user == "r" and computer == "s") or
            (user == "p" and computer == "r") or
            (user == "s" and computer == "p")):
        print('You won!')
    else:
        print('You lose!')


def terminate():
    continue_game = input('Do you want to continue? (y/n): ').lower()
    if continue_game == 'n':
        print('Thank you for playing!')
        return False
    return True


while True:
    user_choice = get_user_choice()
    computer_choice = random.choice(choices)
    display_choices(user_choice, computer_choice)
    winner(user_choice, computer_choice)
    if not terminate():
        break
