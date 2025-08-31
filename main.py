# oop object Oriented Programming -obyektga yo'naltiga dasturlash
from idlelib.browser import file_open

from pydantic_core.core_schema import model_field


#oop  tortta tamoyli mavjudL:
# 1. Inkapsulatsiya;
# 2. Abstraktsiya;
# 3. Voriolik - Inheritance ota yoki super class deyiladi
# 4. Polimorfizm


# class Student:
#     """ Student nomli class yaratamiz ma'lumotlar """
#     def __init__(self,name,lastname,old,year,):
#         self.name = name
#         self.lastname = lastname
#         self.old = old
#         self.year = year
#
#     def info(self):
#         print(f" {self.name} {self.lastname} {self.old} {self.year}")
    # def __str__(self):
    #     return f" {self.name} {self.lastname} {self.old} {self.year}"


# talaba1 = Student('adxam','diyorbek',23,2025)
# print(talaba1)
# talaba1.info()



# class Car:
#     """ Car avto salon yaratamiz """
#     def __init__(self,mode,model,color,year):
#         self.mode = mode
#         self.model = model
#         self.color = color
#         self.year = year
#
#     def info(self):
#         print(f"Men bugun {self.mode} oldim -{self.model} rangi -{self.color} yili -{self.year}")
#
#
# salon_one = Car('Bmw',"M5 f60","black","2013")
#
# salon_one.info()


# from decimal import Decimal
# print(Decimal(19)/Decimal(155)*Decimal(155)/Decimal(19))


#SET vs GET
import json

class Bank:
    def __init__(self,name,password=None,id=None):
        self.name = name
        self.password = password if password else None
        self.id = id if id else None
        self.activate = True if id else False

    def to_dict(self):
        return {
            "name":self.name,
            "id":self.id,
            "password":self.password,
            "activate": self.activate
        }

menu = """ 
1. Pilashtik karta royhatdan o'tin
2. Update karta password yangilash
3. Malumotlar faylingni ko‘rishni xohlaysan
4. Exit 
"""
file_name = "i.json"

def load_data():
    try:
        with open(file_name, "r", encoding="utf-8")as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def wirted_data(data):
    with open(file_name, "w", encoding="utf-8") as f:
       json.dump(data, f, indent=5,ensure_ascii=False)


def number_One():
    data = load_data()
    name = input("name kirting")


    password = int(input("9ta son kirting"))
    id = int(input("4 data kirting"))
    if id == 4:
        print("idsiz  xato berdi")
    elif password == 9:
        print("xato berdi 9ta kam ")

    date = Bank(name,password,id)
    data[id]=date.to_dict()
    wirted_data(data)
    print("✅ Karta ro'yxatdan o'tkazildi!")

def number_Two():
    updata = load_data()
    id  = input("Karta kirting ").strip()
    if id in updata:
        new_password = input("Yangi parol (9 ta raqam) kiriting: ").strip()
        if not (new_password.isdigit() and len(new_password) == 9):
            print("❌ Parol faqat 9 ta raqam bo'lishi kerak!")
            return
        updata[id] = new_password
        wirted_data(updata)
        print("🔑 Parol yangilandi!")
    else:
        print("❌ Bunday karta topilmadi!")

def number_three_show_dataes():
    try:
        with open(file_name,'r',encoding='utf-8')as f:
            data = json.load(f)
            print(json.dumps(data,indent=4,ensure_ascii=False))
    except  FileNotFoundError:
        print("❌ Fayile topmadi ")

def royhat():
    while True:
        print(menu)
        try:
            enterone = int(input("Menu tanlang: "))
        except ValueError:
            print("Faqat raqam kiriting!")
            continue

        if enterone == 1:
            number_One()
            print("Welcome Bank ")
        elif enterone == 2:
            number_Two()
            print("Update Bank ")
        elif enterone == 3:
            number_three_show_dataes()
            print("Dastur tugadi.")
        elif enterone == 4:
            print("Dastur tugadi.")
            exit()
        else:
            print("Bunday menu mavjud emas!")
            break

royhat()