class Restaurant:
    def __init__(self,name,type):
        self.name =name
        self.type =type
    def descraibe_reistaurant(self):
        print(f"{self.name}")
        print(f"{self.type}")
    def open_restaurant(self):
        print(f"{self.name} sekarang sedang buka")
        
restaurant1 = Restaurant("ampera", "Masakan Padang")
print("Nama Restoran :", restaurant1.name)
print("Jenis Masakan :", restaurant1.type)
restaurant1.descraibe_reistaurant()
restaurant1.open_restaurant()

restaurant2=Restaurant("jepang","sushi")
print("Nama Restauran:",restaurant2.name)
print("Jenis Masakan:", restaurant2.type)
restaurant2.descraibe_reistaurant()
restaurant2.open_restaurant()
 
restaurant3=Restaurant("kfc","burger")
print("Nama restauran;", restaurant3.name)
print("jenis masakan:", restaurant3.type)
restaurant3.descraibe_reistaurant()
restaurant3.open_restaurant()
 #2
class User:
    def __init__(self, first_name, last_name, ege, city, univ):
        self.first_name = first_name
        self.last_name = last_name
        self.ege = ege
        self.city = city
        self.univ = univ

    def discraibe_user(self):
        print(self.ege)
        print(self.city)
        print(self.univ)
    def greet_user(self):
        print("hallo", self.first_name, self.last_name, "selamat datang di profil saya")

my_user = User("mizan", "mustafa", "19", "riau", "uin suska")

print("Nama depan saya:", my_user.first_name)
print("Nama belakang saya:", my_user.last_name)
print("umur saya:", my_user.ege)
print("kota saya:", my_user.city)
print("kampus saya:", my_user.univ)

my_user.discraibe_user()
my_user.greet_user()
            
        