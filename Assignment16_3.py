def Add(no1, no2):
    ans = 0
    ans = no1 + no2
    return ans

def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))

    ret = Add(value1, value2)
    print("Addition is :", ret)

if __name__ == "__main__":
    main()
