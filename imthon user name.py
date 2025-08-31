class Users:
    def __init__(self, name, surname, phone, password, ):
        self.name = name
        self.surname = surname
        self.phone = phone
        self.password = password
        self.admin = False
        self.teacher = False
        self.student = False

    def hash_password(self,password):
        hashlash = ''.join(chr(ord(i)*2)for i in password)
        return hashlash


all_person_user_date = []

def royhat():
    while True:
        print("1️⃣):Ro'yxat:")
        print("2️⃣):chiqish:")
        i = input("kiriting 1/2):")
        if i == "1":
            print("Bo'shlandi Ro'yxat-------🔽🔽")
        elif i == "2":
            exit()
        break

def register():
    royhat()
    name = input("Ismsiz kirting:")
    surname = input("Familaya kirting:")
    phone = input("Telefon kirting:")
    password = input("Parolni kirting:")
    hashed = Users.hash_password(Users, password)
    new_obekt = Users(name,surname,phone,hashed)
    def user_moder():
        while True:
            print("1)-:Admin:")
            print("2)-:Teacher:")
            print("3)-:Student:")
            person_user_check = input("Kimsiz tanlaysiz 1/3:")
            if person_user_check == "1":
                new_obekt.admin = True
                new_obekt.password
                all_person_user_date.append(new_obekt)
                print(f"admin boldiz: {new_obekt.admin}")
            elif person_user_check == "2":
                new_obekt.teacher = True
                new_obekt.password
                all_person_user_date.append(new_obekt)
                print(f"teacher boldiz: {new_obekt.teacher}")
            elif person_user_check == "3":
                new_obekt.student = True
                new_obekt.password
                all_person_user_date.append(new_obekt)
                print(f"student boldiz: {new_obekt.student}")
            else:
                print("bunday narsani yo'q xato ...?")
                continue
            break
        def login(name, password):
            for i in all_person_user_date:
                if (i.name == name) and (i.password == password):
                    print("--------------------------------------------------------------")
                    print(f"Login muvaffaqiyatli ro'yxatdan o'tdi🙂! Xush kelibsiz {i.name} !")
                    print("--------------------------------------------------------------------------")
                    print(f"Xush kelibsiz := {new_obekt.admin}  ismsiz: {new_obekt.name} || famillay: {new_obekt.surname} || Telefon nomer: {new_obekt.phone} || Parol {new_obekt.password} ")
                    print("------------------------------------------------------------------------------")
                    return True
            print("Login muvaffaqiyatsiz! Ism yoki parol noto'g'ri.")
            return False

        print("------------♻👌  Login boshqattan kiriting  ♻👌------------------")
        login_name = input("Ismingizni kiriting:")
        print("--------------📝 Parolingizni boshqattan kiriting 📝-----------------")
        login_password = input("Parolingizni kiriting:")
        login(login_password,login_name)
    user_moder()
register()