class Restaurant:
    def __init__(self, name, type):
        self.name = name
        self.type = type
        self.number_served = 0

    def describe_restaurant(self):
        print(f"{self.name}")
        print(f"{self.type}")

    def open_restaurant(self):
        print(f"{self.name} sekarang sedang buka")

    def number_served_(self):
        print(f"Jumlah pelanggan telah dilayani: {self.number_served}")

    def set_number_served(self, number):
        self.number_served = number
        print(f"Jumlah pelanggan yang telah dilayani: {self.number_served}")
 
    def increment_number_served(self, number):
        self.number_served += number
        print(f"Jumlah pelanggan bertambah {number}, total sekarang {self.number_served} dalam sehari") 


restaurant1 = Restaurant("ampera", "Masakan Padang")

print("Nama Restoran :", restaurant1.name)
print("Jenis Masakan :", restaurant1.type)

restaurant1.open_restaurant()

restaurant1.set_number_served(25)
restaurant1.number_served_()

restaurant1.increment_number_served(100)
restaurant1.number_served_()

print("SOAL NOMOR 2")

 #2
class User:
    def __init__(self, first_name, last_name, age, city, univ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.city = city
        self.univ = univ
        self.login_attempts = 0

    def describe_user(self):
        print(f"{self.first_name}")
        print(f"{self.last_name}")
        print(f"{self.age}")
        print(f"{self.city}")
        print(f"{self.univ}")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0



user1 = User("Mizan", "Mustafa", 19, "riau", "uin suska")
print("first name:", user1.first_name)
print("last name:", user1.last_name)
print("age:", user1.age)
print("city:", user1.city)
print("univ:", user1.univ)


user1.increment_login_attempts()
user1.increment_login_attempts()
user1.increment_login_attempts()


print("Jumlah login attempts:", user1.login_attempts)

user1.reset_login_attempts()

print("Login attempts setelah reset:", user1.login_attempts)