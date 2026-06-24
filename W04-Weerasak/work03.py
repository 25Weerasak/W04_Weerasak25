# if - else
a = float(input("กรุณาใส่ค่าเลข: "))

if a >= 1:
    print("ค่าเป็นบวก")
elif a== 0:
    print("ค่าเป็น0")
else:
    print("ค่าเป็นลบ") 

# Username Password
username = input("Username: ")
password = str(input("Password: "))

if username =="admin" and password =="1234":
    print("login สำเร็จ")
else:
    print("username,password ไม่ถูกต้อง")
