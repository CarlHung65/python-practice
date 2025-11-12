while True:
    first_num = input("Enter first number: ")
    if first_num == 'q':
        break
    second_num = input("Enter second number: ")
    if second_num == 'q':
        break
    try:
        sum = int(first_num) + int(second_num)
    except ValueError:
        print("Please Enter number")
    else:
        print(sum)