from art import logo
import os
import random

def print_total():
    print(f"Your Cards: {users_hand}, Current Score: {user_total}")
    print(f"Dealer's Hand: {dealers_hand} Dealer Total: {dealer_total}")

def print_hands():
    """Prints the user's hand and the first card of the dealer's card"""
    print(f"Your Cards: {users_hand} Current Score: {user_total}")  # Prints the users hand and score
    print(f"Dealer's First Card: {dealers_hand[0]}")

def add_user_card():
    """Adds a card to the user's hand"""
    card = random.choice(deck_of_cards)  # Grabs a random card from the deck
    users_hand.append(card)  # Adds the card to the users hand
    deck_of_cards.remove(card)  # Removes the card from the deck
    return card

def add_dealer_card():
    """Adds a card to the dealer's hand"""
    card = random.choice(deck_of_cards)  # Grabs a random card from the deck
    dealers_hand.append(card)  # Adds the card to the computers hand
    deck_of_cards.remove(card)  # Removes the card from the deck
    return card

play_black_jack = True # Set boolean
while play_black_jack:
    users_hand = []
    dealers_hand = []
    count = 0
    user_total = 0
    dealer_total = 0
    winning_number = 21
    deck_of_cards = [
        11, 11, 11, 11,  # Aces
        10, 10, 10, 10,  # Kings
        10, 10, 10, 10,  # Queens
        10, 10, 10, 10,  # Jacks
        10, 10, 10, 10,  # Tens
        9, 9, 9, 9,  # Nines
        8, 8, 8, 8,  # Eights
        7, 7, 7, 7,  # Sevens
        6, 6, 6, 6,  # Sixes
        5, 5, 5, 5,  # Fives
        4, 4, 4, 4,  # Fours
        3, 3, 3, 3,  # Threes
        2, 2, 2, 2,  # Twos
    ]
    play = input("Do you want to play a game of Black Jack? Type 'y' or 'n'\n>").lower() # capture input
    if play == 'y':
        print(logo)  # Prints Logo

        while count <= 1: # Gives both the player and the computer two cards to start with
            user_card = add_user_card()
            dealer_card = add_dealer_card()
            user_total += user_card
            dealer_total += dealer_card
            count+=1 # Adds one to the count

        while True:
            print_hands()
            another_card = input("Do you want to draw again? 'y' or 'n'\n>").lower()
            if dealer_total < 16:
                dealer_card = add_dealer_card()
                dealer_total += dealer_card

            if another_card == 'y':
                user_card = add_user_card()
                user_total += user_card

                if user_total < 21:
                    continue

                elif user_total > 21:
                    if 11 in users_hand:
                        users_hand.remove(11)
                        users_hand.append(1)
                        user_total -= 10
                        continue
                    if dealer_total > 21:
                        os.system('cls')
                        print_total()
                        print("It's a Draw!")
                        break
                    else:
                        os.system('cls')
                        print(f"Your Cards: {users_hand}, Current Score: {user_total}")
                        print(f"Dealer's Hand: {dealers_hand} Dealer Total: {dealer_total}")
                        print("You Lose!")
                        break
                continue

            elif another_card == 'n':
                while dealer_total < 16:
                    dealer_card = add_dealer_card()
                    dealer_total += dealer_card
                    if dealer_total > 21:
                        if 11 in dealers_hand:
                            dealers_hand.remove(11)
                            dealers_hand.append(1)
                            dealer_total -= 10
                            continue
                if user_total <= 21 and user_total > dealer_total:
                    os.system('cls')
                    print_total()
                    print("You Win!")
                    break
                elif dealer_total > 21 and user_total <= 21:
                    os.system('cls')
                    print_total()
                    print("You Win!")
                    break
                elif user_total == dealer_total:
                    os.system('cls')
                    print_total()
                    print("It's a Draw!")
                    break
                elif user_total > 21 and dealer_total >= 21:
                    os.system('cls')
                    print_total()
                    print("It's a Draw!")
                    break
                elif dealer_total <= 21 and dealer_total > user_total:
                    os.system('cls')
                    print_total()
                    print("You Lose!")
                    break
                elif user_total > 21 and dealer_total < 21:
                    os.system('cls')
                    print_total()
                    print("You Lose!")
                    break
                else:
                    # Debugging
                    print(f"{users_hand} {user_total}")
                    print(f"{dealers_hand} {dealer_total}")
            continue

    elif play == 'n':
        print("Goodbye!")
        exit(0)

    else:
        print("Please type 'y' or 'n'")
        continue
