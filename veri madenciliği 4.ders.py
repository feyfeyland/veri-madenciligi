# year=21
# while year>18:
#     print("Yetişkinsin")


# #for loop
#fruits=["elma", "armut", "üzüm", "çilek"]
# print(fruits)
# print[fruits[2]]

# for staff in fruits:
#     print(staff)

# for i in range(4):
#     print(fruits[i]) #1den 4e kadar dizi verir

# for i in range(2,4):
#     print(fruits[i])

# for number in range(1,30,4):
#     print(number)

# import random
# abc=["a","b" "c", "d", "e", "f"]
# number=[1,2,3,4,5,6,7,8,9]
# symbol=["+", ".", "&", "()", ",", "^"]
# print("Şifre üreticisine hoşgeldin!")
# number_of_letters=int(input("Kaç tane harf istersin: "))
# number_of_symbol=int(input("Kaç tane sembol: "))
# number_of_numbers=int(input("Kaç tane sayı olsun: "))
# # password=""
# # for character in range(1, number_of_letters+1):
# #     random_letters=str(random.choice(abc))
# #     password+=random_letters
# # print(password)
# # for character in range(1, number_of_letters+1):
# #     random_number=str(random.choice(number))
# #     password+=random_number
# # print(password)
# # for character in range(1, number_of_letters+1):
# #     random_symbol=str(random.choice(symbol))
# #     password+=random_symbol
# # print(f"Oluşturulan şifre: {password}")

# password=[]
# for character in range(0,number_of_letters):
#     password.append(random.choice(abc))
# for character in range(0,number_of_symbol):
#     password.append(random.choice(symbol))
# for character in range(0,number_of_numbers):
#     password.append(random.choice(number))
# print(password)
# random.shuffle(password) #dizinin içindeki sıralamayı karıştırır
# password_last=""
# for staff in password:
#     password_last+=str(staff)
# print(f"Belirlenen şifre: {password_last}")




print(len("Hello"))

def my_function():
    print("Benim adım feyza")

my_function()
my_function()
my_function()
my_function()
my_function()
my_function()
