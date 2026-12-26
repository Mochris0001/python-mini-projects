print()  
print("===== STUDENT MANAGEMENT SYSTEM =====\n")

users = {}

add_student = "yes"

while add_student == "yes":
    username = input("Enter your name: ")
    age = int(input("Enter your age: "))
    course = input("Enter the course you are studying: ")
    level = int(input("What is your level: "))
    grade = float(input("Enter your current CGPA: "))

    users[username] = {}
    users[username]["Age"] = age
    users[username]["Course"] = course
    users[username]["Level"] = level
    users[username]["Grade"] = grade

    additional_entry = input("Would you like to register another student? (Yes/No): ").lower()
    if additional_entry == "no":
        add_student = "no"

# for user in users:
#     print(user)