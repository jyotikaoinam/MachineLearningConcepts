name=input("Enter your name: ")
birthyear=input("Enter your birthage: ")
currentyear=2025
try:
    birthyear=int(birthyear)
    if 1900<=birthyear<=currentyear:
        age=currentyear-birthyear
        print(f"Hello {name}, you are {age} years old in {currentyear}.")                                                                                                                                   
    else:
        print("Please enter a valid birth year between 1900 and current year")
except ValueError:
    print("Invalid input. Please enter a numeric value for birth year.")
            