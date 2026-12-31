#1. Why is indentation important in Python?
  #Indentation is important in Python because it defines a block of code. It tells Python which statements belong together.

#2 2. What is the difference between if, if-else and elif?

#- if: Executes code when a condition is true.
#- if-else: Executes one block if the condition is true and another if it is false.
#- elif: Checks another condition when the previous condition is false.

#3. Build an EVC Plus program

#pin = input("Enter your PIN: ")

#balance = 100

#if pin == "1234":
    #amount = float(input("Enter amount: "))

    #if amount <= balance and amount > 0:
     #   balance = balance - amount
    #   print("Transaction successful")
    #   print("Remaining balance:", balance)

    #lse:
      #  print("Insufficient balance or invalid amount")

#else:
#    print("Incorrect PIN")

#4. Check voting eligibility
 #age = int(input("Enter your age: "))
#nationality = input("Enter your nationality: ")

#if age >= 18 and nationality.lower() == "somali":
    #print("You are eligible to vote")
#else:
    #print("You are not eligible to vote")

#5. Check whether a number is positive, negative or zero
 #number = float(input("Enter a number: "))

#if number > 0:
  #  print("Positive number")

#elif number < 0:
 #   print("Negative number")

#else:
#    print("Zero")

#6. Check whether a number is even or odd
  #number = int(input("Enter a number: "))

#if number % 2 == 0:
    #print("Even number")

#else:
 #   print("Odd number")