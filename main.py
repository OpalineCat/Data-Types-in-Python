# Data types in python                           
name = input("what is your name?")
grade = int(input("which grade do you study in?"))
height = float(input("What is your height - in cm?"))
student = bool(input("Are you a student - answer in true or false?"))

print("I am" , name , "and i study in" , grade , "grade. I am" , height , "cm tall and it is" , student , "that I am a student.")
print(type(name))

# Type casting/ Converting one data type to another data type
new_height = int(height)
print(new_height)

#String operations
word = "nice"
print("first letter" , word[0])
print("last letter", word[-1])
print("number of characters", len(word))
print(word[1:3])