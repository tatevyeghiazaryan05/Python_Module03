import random


def gen_player_achievements(achivments: list[str]) -> set[str]:
    count = random.randint(1, len(achivments))
    chosen = random.sample(achivments, count)
    return set(chosen)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    achievements = ['First Steps', 'Boss Slayer', 'Treasure Hunter',
                    'Crafting Genius', 'World Savior', 'Master Explorer',
                    'Collector Supreme', 'Untouchable', 'Strategist',
                    'Unstoppable', 'Speed Runner', 'Survivor', 'Sharp Mind']
    Alice = gen_player_achievements(achievements)
    Bob = gen_player_achievements(achievements)
    Charlie = gen_player_achievements(achievements)
    Dylan = gen_player_achievements(achievements)
    print(f"Player Alice: {Alice}")
    print(f"Player Bob: {Bob}")
    print(f"Player Charlie: {Charlie}")
    print(f"Player Dylan: {Dylan}")
    all_achivments = set(achievements)
    print(f"\nAll distinct achievements: {Alice.union(Bob, Charlie, Dylan)}")
    print(f"\nCommon achievements: {Alice.intersection(Bob, Charlie, Dylan)}")
    print(f"\nOnly Alice has: {Alice.difference(Bob.union(Charlie, Dylan))}")
    print(f"Only Bob has: {Bob.difference(Alice.union(Charlie, Dylan))}")
    print(f"Only Charlie has: {Charlie.difference(Alice.union(Bob, Dylan))}")
    print(f"Only Dylan has: {Dylan.difference(Alice.union(Bob, Charlie))}")
    print(f"\nAlice is missing: {all_achivments.difference(Alice)}")
    print(f"Bob is missing: {all_achivments.difference(Bob)}")
    print(f"Charlie is missing: {all_achivments.difference(Charlie)}")
    print(f"Dylan is missing: {all_achivments.difference(Dylan)}")
