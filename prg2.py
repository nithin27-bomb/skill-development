student={
    "name":"nithin",
    "age":20,
    "cgpa":8.6
}

print(student["name"])
print(student.get("age"))

student["college"]="presidency university"
student["cgpa"]=8.6

for key,value in student.items():
    print(f"{key}:{value}")

if "name" in student:
    print("name exists")
