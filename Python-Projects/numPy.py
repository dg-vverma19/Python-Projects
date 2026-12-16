# This is a program using numpy to perform basic vector operations 
import numpy as np

# Intialize empty lists to store vector values
v1 = []
v2 = []

def addValues(v1, v2):
    num = int(input("Enter x value of vector 1: "))
    v1.append(num)

    num = int(input("Enter y value of vector 1: "))
    v1.append(num)

    num = int(input("Enter z value of vector 1: "))
    v1.append(num)

    num = int(input("Enter x value of vector 2: "))
    v2.append(num)

    num = int(input("Enter y value of vector 2: "))
    v2.append(num)

    num = int(input("Enter z value of vector 2: "))
    v2.append(num)

def addVectors(v1, v2):
    return v1 + v2

def multiplyVector(vector, scalar):
    return vector * scalar

def subtractVector(v1, v2):
    return v1 - v2

# Can use a loop, but this is more visual for club
addValues(v1,v2)

# Covert normal list into vectors
vector_a = np.array(v1)
vector_b = np.array(v2)

# Prompt user for what operation they want to do
userChoice = ""
while (userChoice != "Q"):
    userChoice = input("A(add vectors), M(multiply vector by scalar), S(subtract vectors) ")
    if (userChoice == "A"):
        # Call the add vectors method to add 2 vectors passed in
        print(addVectors(vector_a, vector_b))
    elif (userChoice == "M"):
        # Prompt user for which vector they would like to use, and what scalar they would like to multiply it with
        vectorNum = int(input("Which vector would you like to multiply a scalar with? 1 or 2? "))
        scalar = int(input("Please enter a whole number to multiply your vector with: "))

        # Check which vector it is 
        if (vectorNum == 1): vector = vector_a
        else: vector = vector_b

        # Multiply correct vector with scalar 
        print(multiplyVector(vector, scalar))
    elif (userChoice == "S"):
        print(subtractVector(vector_a, vector_b))
    else:
        # Print good bye message
        print("Thank you for using this program! Good bye!")
        break
