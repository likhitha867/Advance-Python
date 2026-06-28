students=[
    {
        "name":"Likhi",
        "age":21,
        "branch":"CSE"
    },
    {
        "name":"Yashasvi",
        "age":20,
        "branch":"ECE"
    },
    {
        "name":"Aishwarya",
        "age":22,
        "branch":"MECH"
    }
]
while True:
 print("=======Menu======")
 print("1.Add Student\n2.View Students\n3.Search Student\n4.Delete Student\n5.Exit")
 choice=int(input("enter your choice:"))
 if choice==1:
    name=(input("enter the name of the student:"))
    age=int(input("enter the age of the student:"))
    branch=(input("enter the branch of the student:"))
    student={
        "name":name,
        "age":age,
        "branch":branch
    }
    students.append(student)
 elif choice==2:
     for x in students:
         print("Name:",x["name"])
         print("Age:",x["age"])
         print("Branch:",x["branch"])
 elif choice==3:
    search_name=input("enter the name of the student to search:").upper()
    found=False
    for y in students:
        if y["name"].upper()==search_name:
            print("Name:",y["name"])
            print("Age:",y["age"])
            print("Branch:",y["branch"])
            found=True
    if not found:
        print("Student not found.")
 elif choice==4:
    delete_name=input("enter the name of the student to delete:").upper()
    found=False
    for z in students:
        if z["name"].upper()==delete_name:
             students.remove(z)
             print("Student deleted successfully.")
             found=True
             break
        if not found:
            print("student not found.")
 elif choice==5:
     print("Exit")
 else:
    print("Invalid choice.")

