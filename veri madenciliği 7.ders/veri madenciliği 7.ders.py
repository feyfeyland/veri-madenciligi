#veri seti ile bir sonuç birleştirme/ 2 tane veri seti / örneğin; sahibinden evin kaç odası kaç metre gibi örneğin karşılaştırma yapılacak 
#veri setlerini kaggle ile bulabilirsin  sol tarafta 3 çizgi olan yerde datasets var


# import pandas as pd
# cars=pd.read_csv("cars.csv" , index_col=0) #0,1,2,3 diye sıralamayı yapmaz
# print(cars)


# european_capitals={'spain' : 'madrid' , 'france' : 'paris' , 'germany' : 'berlin' , 'norway' : 'oslo'}
# print(european_capitals['spain'])
# print(european_capitals.keys())
# print(european_capitals.values())

# europe_is_wide = {
#     'spain': {
#         'capital': 'madrid',
#         'population': 46.77
#     },
#     'france': {
#         'capital': 'paris',
#         'population': 66.03
#     }
# }

# class1={'çağlar' : {'school_no' : 1033 , 'birthplace' : 'izmir'}, 'kaan' :{'school_no' : '24my03021' , 'birthplace' : 'istanbul'}}
# print(europe_is_wide['france'] ['capital'])
# print(class1['kaan']['school_no'])

# data={'school_no' : '24my03008' , 'birthplace':'istanbul'}
# class1['feyza']=data
# print(class1)

#--------------------------------------
names=["amerika","avustralya","japonya","hindistan","rusya"]
right_chair=[True,False,False,False,True]
a_thousand_peoples_cars=[809,731,588,18,200]
import pandas as pd
my_dict={'ülkeler':names,'sağdan_kullananlar':right_chair, 'bin_kişideki_araba':a_thousand_peoples_cars}
cars=pd.DataFrame(my_dict)
print(cars)
satire_names=['us','aus','jap','ın','ru']
cars.index=satire_names
print(cars)
print(cars.loc['jap'])
print(cars.iloc[2])



