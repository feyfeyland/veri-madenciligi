# print("Vücut kitle indeksi")
# kilo=float(input("Kilo: "))
# boy=float(input("boy: "))
# vki=round(kilo/boy**2,2)
# print(f"Vücut kitle indeksiniz {vki}'dir")


#İf yapıları

# if su_seviyesi>60:
#   print("Su tahliye et")
# else: 
#   print("Suyu doldurmaya devam et")


#Lunapark Roller coaster 120 cm den uzun olmanız

# print("Roller coastera hoşgeldiniz")
# boy=int(input("Lütfen boyunuzu cm cinsinden giriniz: "))
# if boy>=120:
#   print("roller coastera binebilirsiniz")
# else:
#   print("Üzgünüz roller coastera binebilmek için en az 120 cm olmanız gereklidir.")


#Karşılaştırma operatörleri <,>,<=,>=, !=, ==


#Yaş şartını da kontrol edelim

# print("Roller coastera hoşgeldiniz")
# boy=int(input("Lütfen boyunuzu cm cinsinden giriniz: "))
# if boy>=120:
#   print("roller coastera binebilirsiniz")
#   yas=int(input("Yaşınızı girin: "))
#   if yas>=18:
#     print("12 Dolar ödemeniz lazım.")
#   else:
#     print("7 dolar ödemeniz lazım")
# else:
#   print("Üzgünüz roller coastera binebilmek için en az 120 cm olmanız gereklidir.")


#12'den küçükse 5 dolar, 12 ile 18 arasındaysa 7 dolar, 18 den büyükse 12 dolar ödesin

# print("Roller coastera hoşgeldiniz")
# boy=int(input("Lütfen boyunuzu cm cinsinden giriniz: "))
# if boy>=120:
#   print("roller coastera binebilirsiniz")
#   yas=int(input("Yaşınızı girin: "))
#   if yas<12:
#     print("5 Dolar ödemeniz lazım.")
#   elif yas<18:
#     print("7 dolar ödemeniz lazım")
#   else:
#     print("12 dolar ödemen lazım")

# else:
#   print("Üzgünüz roller coastera binebilmek için en az 120 cm olmanız gereklidir.")


#vki >25 aşırı kilolu, 18-25 arasındaysa normal, 18 den düşükse zayıf
 
# print("Vücut kitle indeksi")
# kilo=float(input("Kilo: "))
# boy=float(input("boy: "))
# vki=round(kilo/boy**2,2)
# cinsiyet=input("lütfen cinsiyetinizi girin, kadın veya erkek")
# if cinsiyet=="erkek":
#   if vki>25:
#     print("Kilo fazlası")
#   elif vki>18:
#     print("Normal")
#   else:
#     print("zayıf")
# else:
#   if vki>20:
#     print("Kilo fazlası")
#   elif vki>16:
#     print("Normal")
#   else:
#     print("zayıf")


#% operatörü 

# print(123%13)
# print(7%3)

# sayı=int(input("Bir sayı girin:"))
# bölen=int(input("Bölen değerini girin: "))
# kalan=sayı%bölen
# ikiye_bölümünden_kalan=sayı%2


# tek_cift=""
# if ikiye_bölümünden_kalan==0:
#   tek_cift="çift"
# else:
#   tek_cift="tek"
# print(f"{sayı}'nın {bölen}'e bölümünden kalan {kalan} ve sayı {tek_cift}'dir")

#and, or ve not 
#True and True =True
#True and False=False
#False and False=False
#or 
#True or false=True
#True or True=True
#False or False=False
#not 
#not False=True
#not True=False


#12'den küçükse 5 dolar, 12 ile 18 arasındaysa 7 dolar, 18 den büyükse 12 dolar ödesin
#Orta yaş dönemindekilere bedava yani 45 ile 55 yaş arasına bedava
#Fotograf çekimi için 3 dolar para alıyor 
#Toplam ödemeniz gereken tutar belirtilsin

# print("Roller coastera hoşgeldiniz")
# boy=int(input("Lütfen boyunuzu cm cinsinden giriniz: "))
# hesap=0
# if boy>=120:
#   print("roller coastera binebilirsiniz")
#   yas=int(input("Yaşınızı girin: "))
#   if yas<12:
#     print("12 yaştan küçükler için 5 dolar ücret alıyoruz.")
#     hesap=5
#   elif yas<18:
#     print("18 yaştan küçük ve 12'den büyükler için 7 dolar ücret alıyoruz.")
#     hesap=7
#   elif yas>=45 and yas<=55:
#     print("Herhangi bir ödeme yapmanıza gerek yoktur.")
#   else:
#     print("12 dolar ödemen lazım")
#     hesap=12
#   foto=input("Rollercoastera binişte fotoğraf ister misiniz? evet veya hayır\n")
#   if foto=="evet":
#     hesap+=3
#   print(f"toplamda {hesap}$ ödemeniz lazım.")
# else:
#   print("Üzgünüz roller coastera binebilmek için en az 120 cm olmanız gereklidir.")


#Python Pizza Evi
#pizza small mu, medium mu large mı istersin S,M,L
#S için 15$, M için 20$, L için 25 $
#sucuk istersek S için 2$, M ve L için 3 $
#Extra peynir için 1 $

# print("Python Pizza Evine Hoşgeldiniz")
# boyut=input("Hangi boy pizza istersiniz?\n")
# sucuk=input("Pizzanızda sucuk istermisiniz? E veya H\n")
# extra_peynir=input("ilave peynir istermisiniz? E veya H\n")
# hesap=0
# if boyut=="S":
#   hesap+=15
#   if sucuk=="E":
#     hesap+=2
# elif boyut=="M":
#   hesap+=20
#   if sucuk=="E":
#     hesap+=3
# elif boyut=="L":
#   hesap+=25
#   if sucuk=="E":
#     hesap+=3
# else:
#   print("Lütfen doğru pizza boyutu girin")
# if extra_peynir=="E":
#   hesap+=1
# print(f"Sizin toplamda {hesap}$ ödemeniz gerekmektedir.")
