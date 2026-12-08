from typing import Callable

def menu():
    print('1. Start room')
    print('2. Exit program')

def room_menu():
    print('1. Room 1')
    print('2. Room 2')
    print('3. Room 3')

while True:
    menu()

    user_input: str = input("Enter a number in the menu: ")

    if user_input == '1':
        while True:
            room_input: str = input('Enter a room number from the options below: ')

            if room_input == '1':
                pass #This is a place-holder

    elif user_input == "2":
        print('Exiting program...')
        break

    else:
        print('Invalid input. Try again')