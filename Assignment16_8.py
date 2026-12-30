def DisplayStars(no):
    for i in range(no):
        print("*", end=" ")
    print()

def main():
    value = int(input("Enter number : "))

    DisplayStars(value)

if __name__ == "__main__":
    main()
