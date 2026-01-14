#Program to check if the Nth bit is set or not
def setOrNNot(number, n):

    #Make a mask variable by left shifting 1 by n positions equals to 1 or 0
    if number & (1 << (n - 1)):
        print("n/set")
    else:
        print("n/not set")

    number = int(input("Enter the number: "))
    n = int(input("Enter the position of bit to check: "))
    setOrNNot(number, n)