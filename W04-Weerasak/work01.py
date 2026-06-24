# Dictionary
phone_book = {}
phone_book2 = dict()

# สร้างค่าใน dict
student ={
    "name" : "somying",
    "gander" : "Male",
    "age" : "24",
    "tel" : "0927196681"
}

#######################
# แก้ใขค่าใน dict
# student["age"] = 30
# print(student["gander"])
# student["gander"] = "Female"
########################

# print(student["name"])
# print(student["gander"])
# print(student["age"])
# print(student["tel"])

# name_student = student.get("name","ไม่มีข้อมูล")
# print(name_student)
########################
# Dictionary ที่ซับซ้อนขึ้น
class_room = {
    "room_number": "A101",
    "capacity": 30,
    "equipment": ["โปรเจ็กเตอร์", "ไวท์บอร์ด", "เครื่องขยายเสียง"],
    "teacher": {
        "name": "อาจารย์สมศรี",
        "subject": "ภาษาไทย",
        "tel" : "092-719-6681"
    }
}

# print("ข้อมูลห้องเรียน:", class_room["room_number"])
# print(class_room["capacity"])
# print(class_room["equipment"])
##########################

# การลบข้อมูล
# del student["age"]  
# print(student)

# ลบและคืนค่า
removed_value = student.pop("age", "ไม่มีข้อมูล")  
print(student)