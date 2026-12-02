def countdown_to_start():
    for c in range(10, 0, -1):
        if c == 1:
            print(f"{c}...Fight!")
            break
        print(f"{c}...")


# Don't edit below this line


def test():
    print("Counting down to match start:")
    countdown_to_start()
    print("=====================================")


def main():
    test()


main()
