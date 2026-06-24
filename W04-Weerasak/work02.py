# set
music_club = {"รักชาติ" , "สมชาย" , "สมหญิง" , "อานน"}
colors = {"แดง", "เขียว", "น้ำเงิน" , "ส้ม"}
fruits = {"แอปเปิ้ล", "กล้วย" , "ส้ม" , "แตงโม"}

# print(music_club)
# print(f"รายชื่อ {music_club} {colors} {fruits}")
######################################
# Union - รวมกัน 
all_set = music_club | colors | fruits
# print(f"all_set {all_set}")
#######################################
# Intersection (&) รวมส่วนที่เหมือนกัน
colors_fruits = colors & fruits
# print(f"รายชื่อ {colors_fruits}")
######################################
# Difference - ส่วนต่าง หรือ ที่ต่างกัน
dif_colors_fruits = colors - fruits
# print(f"dif {dif_colors_fruits}")
dif_fruits_colors = fruits - colors
# print(f"dif {dif_fruits_colors}")
######################################
# Symmetric Difference (^) ส่วนต่างสมมาตร (คนที่อยู่ในชมรมใดชมรมหนึ่ง แต่ไม่ใช่ทั้งคู่)
syn_colors_fruits = colors ^ fruits
# print(f"syn {syn_colors_fruits}")
######################################
# การตรวจสอบความสัมพันธ์
set_check = {"ส้ม","กล้วย"}
if set_check.issubset(fruits):
    print("have")
else :
    print("don't have")   