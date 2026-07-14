import sys


def valid_score() -> None:
    numbers = []
    counter = 1
    for argument in sys.argv:
        try:
            element = int(argument)
            numbers.append(element)
            counter += 1
        except ValueError:
            print(f"Invalid parameter: '{argument}'")
    if (len(numbers) == 0):
        print(f"No scores provided. Usage: python3"
              f"{sys.argv[0]} <score1> <score2> ...")
    else:
        print_stat(numbers)


def print_stat(numbers: list[int]) -> None:
    total_score = sum(numbers)
    high_score = max(numbers)
    low_score = min(numbers)
    score_range = high_score - low_score
    average_score = total_score / len(numbers)
    print(f"Scores processed: {numbers}")
    print(f"Total players: {len(numbers)}")
    print(f"Total score: {total_score}")
    print(f"Average score: {average_score}")
    print(f"High score: {high_score}")
    print(f"Low score: {low_score}")
    print(f"Score range: {score_range}")


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    valid_score()
