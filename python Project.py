import getpass


class PhoneDirectory:
    def __init__(self):
        # بيانات المسؤول
        self.admin_username = "admin"
        self.admin_password = "admin123"

        # تخزين بيانات الهواتف (رقم الهاتف كمفتاح)
        self.phone_records = {}

        # بيانات أولية للاختبار
        self.test_data()

    def test_data(self):
        """إضافة بيانات أولية للاختبار"""
        test_data = {
            "0591234567": {
                "id": "123456789",
                "name": "Ahmed jaber",
                "age": 30,
                "address": "Gaza Al_remal"
            },
            "0597654321": {
                "id": "987654321",
                "name": "Saja mahmoud",
                "age": 20,
                "address": " KhanYunis"
            }
        }
        self.phone_records.update(test_data)

    def validate_phone(self, numphone):
        """التحقق من صحة رقم الهاتف"""

        return (numphone[:3] == "059") and (len(numphone) == 10) and (numphone.isdigit())

    def validate_id(self, id_num):
        """التحقق من صحة رقم الهوية"""
        return len(id_num) == 9 and id_num.isdigit()


    def admin_login(self):
        """تسجيل دخول المسؤول"""
        print("\n--- login for admin---")
        username = input("ُEnter the username ")
        password =input("Enter the  Password")


        if username == self.admin_username and password == self.admin_password:
            self.admin_panel()
        else:
            print("Wrong username or password!")

    def admin_panel(self):
        """"admin Dashboard"""
        while True:
            print("\n--- admin Dashboard ---")
            print("1. Add anew number")
            print("2.Display All numbers")
            print("3-Searching for details about phone number")
            print("4. Update phone number data")
            print("5. delete phone number ")
            print("6. Exit")

            choice = input("Choose an option")

            if choice == "1":
                self.add_phone_record()
            elif choice == "2":
                self.display_all_records()
            elif choice == "3":
                self.search_phone_record()
            elif choice == "4":
                self.update_phone_record()
            elif choice == "5":
                self.delete_phone_record()
            elif choice == "6":
                break
            else:
                print("the option  not  allowe!")

    def add_phone_record(self):
        """" Add New Phone Record"""
        print("\n-add anew number ---")
        phone = input(" Phone number (starts with 059 and consists of 10 digits ")

        if not self.validate_phone(phone):
            print("the phone numer not coorect!")
            return

        if phone in self.phone_records:
            print("The phone number already exist!")
            return

        id_num = input(" ID number 9 digits ")
        if not self.validate_id(id_num):
            print("the Id numer not coorect!")
            return

        name = input("name: ")
        age = input("age: ")
        address = input("address ")

        self.phone_records[phone] = {
            "id": id_num,
            "name": name,
            "age": age,
            "address": address
        }

        print(" Data has been added successfully!")

    def display_all_records(self):
        """display all record"""
        print("\n--- All phone record---")
        if not self.phone_records:
            print(" No records availabl.")
            return
        for phone in self.phone_records:
            print(f"\nthe phone number is{phone}")
            for data in self.phone_records[phone]:
                print(f" the number:{self.phone_records[phone][data]}")


    def search_phone_record(self, is_user=False):
        """البحث عن سجل هاتف"""
        print("\n---Search the phone number---")
        phone = input("Enter the phone number for search: ")

        if not self.validate_phone(phone):
            print("the phone number not correct!")
            return

        if phone in self.phone_records:
            data = self.phone_records[phone]
            print("\nthe Result Search:")
            print(f"phone number: {phone}")
            print(f"name: {data['name']}")

            if not is_user:  # المسؤول يرى جميع التفاصيل
                print(f" Id number:{data['id']}")
                print(f"age: {data['age']}")
                print(f"address: {data['address']}")
        else:
            print("the phone number not exit!")

    def update_phone_record(self):
        """تعديل سجل هاتف"""
        print("\n---  Edit number data ---")

        phone = input("Enter the phone number to edit the dat: ")

        if not self.validate_phone(phone):
            print("the phone number not correct!")
            return

        if phone not in self.phone_records:
            print("the phone number not exit!")
            return

        data = self.phone_records[phone]
        print("\n Current dat:")
        print(f"1. the id number: {data['id']}")
        print(f"2.name: {data['name']}")
        print(f"3. age: {data['age']}")
        print(f"4. : {data['address']}")

        field = input("\n Select the field number you want to edit1-4) ")

        if field == "1":
            new_id = input("Enter the new id: ")
            if self.validate_id(new_id):
                data['id'] = new_id
                print("Data has been update successfully!")
            else:
                print("the Id numer not coorect!")
        elif field == "2":
            data['name'] = input("Enter the new name: ")
            print("Data has been update successfully!")
        elif field == "3":
            data['age'] = input("Enter the new age: ")
            print("Data has been update successfully!")
        elif field == "4":
            data['address'] = input("Enter the new address: ")
            print("Data has been update successfully!")
        else:
            print("the option not correct!")

    def delete_phone_record(self):
        """حذف سجل هاتف"""
        print("\n--- delete phone number ---")
        phone = input("Enter the numer to delete it: ")

        if not self.validate_phone(phone):
            print("the phone number not correct!")
            return

        if phone in self.phone_records:
            del self.phone_records[phone]
            print("!Data has been delete successfully")
        else:
            print("the phone number not exit!")

    def user_panel(self):
        """واجهة المستخدم العادي"""
        while True:
            print("\n---  Phone Directory User Interface---")
            print("1.searching a phone number")
            print("2. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.search_phone_record(is_user=True)
            elif choice == "2":
                break
            else:
                print("the option not correct!")

    def main_menu(self):
        """القائمة الرئيسية"""
        while True:
            print("-----------------------------------------------")
            print(" Welcome ,the System is ready  now ")
            print("-----------------------------------------------")
            print("1.searching for details about phone number")
            print("2. Admin Dashboard")
            print("3. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.user_panel()
            elif choice == "2":
                self.admin_login()
            elif choice == "3":
                print(" Thank you for using the phone directory.Goodbye!")
                break
            else:
                print("the option not correct!")


# تشغيل البرنامج
def start_program():
    directory = PhoneDirectory()
    directory.main_menu()
start_program()