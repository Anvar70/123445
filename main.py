#1
def an(son1: int,son2: int,son3: int)->float:
    average=(son1+son2+son3)/3
    return average

a,b,c=int(input("1-sonni kiriting:")),int(input("2-sonni kiriting:")),int(input("3-sonni kiriting:"))

print(an(a,b,c))
#2
def reverse_text(text: str)-> str:
    return text[::-1]
txt=input("Matn kiriting: ")
print(reverse_text(txt))
#3
list1=[32,34,54,62,21,90,103,38]
eng_kottasi=list1[0]
for qol in list1:
    if qol>=eng_kottasi:
        eng_kottasi=qol
print(eng_kottasi)
#4
def input_txt()-> str:
    text1=input("Matn kiriting: ")
    text2=input("Yana bir matn kiriting: ")
print(input("familya ism yosh kiriting: "))
