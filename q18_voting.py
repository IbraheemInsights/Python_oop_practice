def check_voting(age):
    if age < 18:
        raise Exception("Error: You are not eligible to vote!")
    else:
        print("You are eligible to vote!")

try:
    age = int(input("Enter your age: "))
    check_voting(age)
except Exception as e:
    print(e)