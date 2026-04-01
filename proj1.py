## personal data collector program
#1 Deatailed use of print() function & input() function
name = str(input("Please enter your name: "))
age = int(input("Please enter your age: "))
gender  = str(input("Please enter your gender: "))
height  = float(input("Please enter your height: "))
Fav_Sports  = str(input("Please enter your favorite sport: "))
print("Thank you for providing your information!")
print("Here is the information you provided:")
print("Name: ", name)
print("Age: ", age)
print("Gender: ", gender)
print("Height: ", height)
print("Favorite Sport: ", Fav_Sports)
#2 data type,variable & operators
current_year = 2026
birth_year = current_year - age
print("You were born in the year: ", birth_year)
#3 type casting constuctors
#i have already used type casting constructors in the above code snippet to convert the input values to the appropriate data types (int for age and float for height).  
#For Coversion of data types, I have used int() to convert the age input to an integer and float() to convert the height input to a floating-point number. This allows me to perform calculations and comparisons with these values later in the program.
#4 id() function & Type() function
print("The data type of your name is: ", type(name))
print("The data type of your age is: ", type(age))
print("The data type of your gender is: ", type(gender))
print("The data type of your height is: ", type(height))
print("The data type of your favorite sport is: ", type(Fav_Sports))
print("The ID of your name is: ", id(name))
print("The ID of your age is: ", id(age))
print("The ID of your gender is: ", id(gender))
print("The ID of your height is: ", id(height))
print("The ID of your favorite sport is: ", id(Fav_Sports)) 
print("Thank you for using the personal data collector program!")
