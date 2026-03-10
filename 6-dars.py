# #15.11.2024
# #mavzu:o'tgan darsni takrorlash👆
#topshiriq:berilgan matnni s
matn ="ertaga bo'lajak dasturchilar kuni!"
matn = matn.split()
print(matn)
a = 0
b = 0
c = 0
d = 0
for x in range(len(matn)):
    a = a + matn[x].count("a")
    a = a + matn[x].count("i")
    a = a + matn[x].count("u")
    a = a + matn[x].count("o")
    a = a + matn[x].count("e")
print("ro'yhatni 1-elementida", a,"ta unli bor")
#topshiriq:
matn = "ertaga dasturchilar kuni!"
matn = matn.split()
print(matn)
n = " "
for x in range(len(matn)):
    if x == 0:
       n = n + matn[x] + " bayram "
    else : 
     n = n + matn[x] + " "
print(n)

