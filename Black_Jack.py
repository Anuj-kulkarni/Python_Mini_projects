import random

def deal_cards():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card


def calculate_score(cards):
        if sum(cards) == 21 and len(cards) == 2:
            return 0
        if 11 in cards and sum(cards) > 21:
            cards.remove(11)
            cards.append(1)

        return sum(cards)

def compare(com_score, u_score):
    if com_score == u_score:
        print("Draw")
    elif com_score == 0:
        print("Lose, oppenent has blackjack")
    elif u_score == 0:
        print("You have blackjack")
    elif com_score >= 21:
        print("You win")
    elif u_score >= 21:
        print("You lose")
    elif u_score >= com_score:
        print("you won")
    else:
        print("You lose")


def play_game():
    user_cards = []
    user_score = -1
    computer_cards = []
    comp_score = -1
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_cards())
        computer_cards.append(deal_cards())

    user_score = calculate_score(user_cards)
    comp_score = calculate_score(computer_cards)

    while not is_game_over:
        print(f"Your cards: {user_cards} , current score: {user_score}")
        print(f"computer cards: {computer_cards[0]}")

        if user_score == 0 or comp_score == 0 or user_score > 21:
            is_game_over = True

        else:
            choice = input("Type to add another card (Y/N): ")
            if choice == "y":
                user_cards.append(deal_cards())
            else:
                is_game_over = True

    while comp_score != 0 and comp_score < 17:
        computer_cards.append(deal_cards())
        comp_score = calculate_score(computer_cards)


    print(f"Your cards: {user_cards} , current score: {user_score}")
    print(f"computer cards: {computer_cards}, current score: {comp_score}")
    print(compare(comp_score, user_score))

while input("Do you want to play game (Y/N): ") == "y":
    play_game()