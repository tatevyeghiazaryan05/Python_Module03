import random


if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    players = ['Alice', 'bob', 'Charlie',
               'dylan', 'Emma', 'Gregory',
               'john', 'kevin', 'Liam']

    capitalized_list = [
        player.capitalize()
        for player in players
    ]

    initial_capitalized_list = [
        player
        for player in players
        if player[0].isupper()
    ]

    scores = {
        player: random.randint(0, 1000)
        for player in capitalized_list
    }

    average = sum(scores.values()) / len(scores)

    high_scores = {
        name: score
        for name, score in scores.items()
        if score > average
    }
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {capitalized_list}")
    print(f"New list of capitalized names only: {initial_capitalized_list}")
    print(f"Score dict: {scores}")
    print(f"Score average is {round(average, 2)}")
    print(f"High scores: {high_scores}")
