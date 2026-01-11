# import random
# random_number=random.randint(30,40)
# print(random_number)


# import random
# import my_module
# number=random.randint(30,40)#başlangıç ve son dahil
# print(number)
# print(my_module.my_favourite_number)


# random_number=random.random()#0 dan 1 e kadar ama 1 dahil değil
# print(random_number)


# random_float=random.uniform(1.5,2.8)
# print(random_float)

# import random
# heads_tails=random.randint(0,1)
# if heads_tails==0:
#     print("Tura")
# else:
#     print("Yazı")

# import random
# membrane=random.randint(1,6)
# if membrane==1:
#     print("Hep yek")
# elif membrane==2:
#     print("Düşeş")
# elif membrane==3:
#     print("Üç")
# elif membrane==4:
#     print("Dört")
# elif membrane==5:
#     print("Beş")
# else:
#     print("Altı")


# citys=["İzmir" , "İstanbul" , "Muğla" , "Ankara" , "Bilecik"]
# print(citys)
# print(citys[3])
# citys.append("Bursa")#sonuna eklemek için kullanılır
# # print(citys)
# citys.extend(["Manisa" , "Aydın"])#1 den fazla şehir eklerken kullanılır
# print(citys)


# #my
# import random
# friends=[]
# name1=input("Adınızı girin:")
# friends.append(name1)
# name2=input("Adınızı girin:")
# friends.append(name2)
# name3=input("Adınızı girin:")
# friends.append(name3)
# name4=input("Adınızı girin:")
# friends.append(name4)
# name5=input("Adınızı girin:")
# friends.append(name5)
# index=random.randint(0,4) #choise ile yapılabilir
# print(f"Seçilen kişi: {friends[index]}")

# import random
# name_list=[]
# login1=input("masadaki 1. ismi gir: ")
# name_list.append(login1)
# login2=input("masadaki 2. ismi gir: ")
# name_list.append(login2)
# login3=input("masadaki 3. ismi gir: ")
# name_list.append(login3)
# login4=input("masadaki 4. ismi gir: ")
# name_list.append(login4)
# login5=input("masadaki 5. ismi gir: ")
# name_list.append(login5)
# payment_bill=random.randint(0,len(name_list)-1)
# print(f"Hesabın kiteneceği arkadaşımız {name_list[payment_bill]}")


# Rock Paper Scissors ASCII Art

# Rock
rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

# Paper
paper="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

# Scissors
scissors="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

# import random
# options=[rock,paper,scissors]
# user_selection=int(input("Seçimini yap: taş için 0, kağıt için 1, makas için 2: "))
# if user_selection<0 or user_selection>2:
#     print("Yanlış seçim üzgünüm kaybettin!")
# else:
#     print("Sen seçimini yaptın!")
#     print(options[user_selection])
#     computer_selection=random.randint(0,2)
#     print("Bilgisayarın seçimi: ")
#     print(options[computer_selection])

#     if user_selection==computer_selection:
#         print("Berabere")
#     elif (user_selection==0 and computer_selection==2) or (user_selection==1 and computer_selection==0) or (user_selection==2 and computer_selection==1):
#         print("Tebrikler kazandınız")
#     else:
#         print("Kaybettin")

import random
options=["rock","paper","scissors"]
print("Taş , kağıt , makas oyununa hoşgeldin. Oyundan çıkmak için 'q' yaz")
while True:
    user_selection=input("Seçimini yap; taş için 0, kağıt için 1, makas için 2, oyundan çıkmak için 'q':  ")
    if user_selection.lower()=='q':
        print("Oyun bitti, görüşmek üzere")
        break
    if not user_selection.isdigit():
        print("Geçersiz. Tekrar dene")
        continue
    user_selection=int(user_selection)
    if user_selection<0 or user_selection>2:
        print("Yanlış seçim üzgünüm kaybettin!") 
        continue
    
    print("Sen seçimini yaptın!") 
    print(options[user_selection])
    computer_selection=random.randint(0,2)
    print("Bilgisayarın seçimi: ")
    print(options[computer_selection])
    if user_selection==computer_selection:
        print("Berabere")
    elif (user_selection==0 and computer_selection==2) or (user_selection==1 and computer_selection==0) or (user_selection==2 and computer_selection==1):
        print("Tebrikler kazandınız")
    else:
        print("Kaybettin")



  

  
   