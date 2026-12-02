def countdown_to_start():
    for i in range(10, 0, -1):
        while i < 1:
            print(i)
        print (f"{i} + ...Fight!")
            


# Don't edit below this line


def test():
    print("Counting down to match start:")
    countdown_to_start()
    print("=====================================")


def main():
    test()


main()
