import random, os
import art, game_data
def clear(): return os.system('clear')

def game():
    """The entire gameplay of Higher or Lower!"""
    score = 0
    airlineA = random.choice(game_data.airlines)
    fleetA = airlineA['aircraft_count']
    compare = f"{airlineA['name']}, with fleet such as {airlineA['description']}, from {airlineA['country']}\n"
    text = ''

    while True:
        airlineB = random.choice(game_data.airlines)
        print(art.logo)
        print(text, '\nCompare A:')
        fleetB = airlineB['aircraft_count']
        print(compare, art.vs)
        against = f"{airlineB['name']}, with fleet such as {airlineB['description']}, from {airlineB['country']}\n"
        print(f"Against B: \n{against}")

        ask=input("Which has more fleet? Type 'A' or 'B': ").upper()

        if airlineA['name'] == airlineB['name']:
            score += 1
            text = f"You're right! Current score: {score}.\n"
        elif fleetA > fleetB and ask=='A':
            score += 1
            clear()
            text = f"You're right! Current score: {score}.\n"
            airlineA, fleetA, compare = airlineB, fleetB, against
        elif fleetB > fleetA and ask == "B":
            score += 1
            clear()
            text = f"You're right! Current score: {score}.\n"
            airlineA, fleetA, compare = airlineB, fleetB, against

        else:
            clear()
            print(art.logo)
            print(f"\nSorry, that's wrong. Final score: {score}")
            break

game()