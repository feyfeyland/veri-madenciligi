# print("Merhaba dünya")
# name=input("Adınızı girin:\n")
# # print(name)
# surname=input("Soyisminizi giriniz: ")
# full_name=name+surname
# print("Hoşgeldin "+full_name)
# print(len(full_name))


# #Band Name Generator
# print("Welcome to the Band name Generator")
# city=input("what is the name of the city you grew in?\n")
# pet=input("What is your pet's name?\n")
# print("Your band name could be " + city+ " " + pet)


# turkish_id="12345678910"
# print(len(turkish_id))


# number1="123"
# number2="234"
# print(int(number1)+int(number2))
# print(1_243_234_457)
# #+,-,/,*,**
# print(2**3)
# print(14578%4)


# print("Vücut kitle indeksi hesaplama programına hoşgeldiniz")
# weight=float(input("Kilonuzu giriniz: "))
# height=float(input("Boyunuzu (metre cinsinden) giriniz: "))
# indeks=round(weight/(height**2),2)
# print(f"Vücut kitle indeksiniz {indeks} dir.")

total_payment=float(input("Lütfen toplam hesabınızı giriniz:"))
tip=float(input("Ne kadar bahşiş vermek istersiniz?"))
total=round(total_payment+(total_payment*tip/100),2)
print(f"Toplam ödemeniz {total} dir.")
number_of_people=float(input("Lütfen kişi sayısı giriniz:"))
payment_per_person=round(total/number_of_people)
print(f"Kişi başı ödeyeceğiniz tutar {payment_per_person} dir.")


