import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if (len(sys.argv) == 1):
        print("No arguments provided!")
        print(f"Total arguments: {len(sys.argv)}")

    else:
        print(f"Arguments received: {len(sys.argv) - 1}")
        counter = 1
        for argument in sys.argv[1:]:
            print(f"Argument {counter}: {argument}")
            counter += 1
        print(f"Total arguments: {len(sys.argv)}")
