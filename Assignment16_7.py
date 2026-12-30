def ChkDivisible(no):
    if(no % 5 == 0):
        return True
    else:
        return False

def main():
    value = int(input("Enter number : "))

    ret = ChkDivisible(value)
    print(ret)

if __name__ == "__main__":
    main()
