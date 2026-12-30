def DisplayLength(name):
    count = 0
    for ch in name:
        count = count + 1
    print(count)

def main():
    text = input("Enter name : ")

    DisplayLength(text)

if __name__ == "__main__":
    main()
