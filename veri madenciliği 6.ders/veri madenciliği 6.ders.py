#//py -3.13 -m pip install pandas numpy matplotlib




#matplotlib
import matplotlib.pyplot as plt 
# years=[1950,1970,1990,2010] 
# populution=[2.159,3.692,5.263,6.972]    
# plt.plot(years,populution) #düz çizgi halinde eğimi gösterir.
# plt.scatter(years,populution) #nokta halinde eğimi gösterir.
# plt.show()
import pandas as pd
import numpy as np
data=pd.read_csv(r"C:\Users\fey_b\OneDrive\Masaüstü\veri madenciliği\veri madenciliği 6.ders\gdp_data.csv", skiprows=4)
years=[str(y) for y in range(2000,2024)]
print(years)
columns=["Country Name", "Country Code"]+years
print(columns)
selected_data=data.loc[:,columns].copy()
print(selected_data.head())
print(selected_data.dtypes)
for y in years:
    selected_data.loc[:,y]=pd.to_numeric(selected_data[y], errors='coerce')
print(selected_data.dtypes)
missing_before=selected_data[years].isnull().sum() #kayıp verileri bulmak için kullanılır.
print(missing_before)
filled_data=selected_data.copy()
filled_data.loc[:,years]=filled_data[years].interpolate(axis=1)
missing_after=filled_data[years].isnull().sum()
number_of_occupants=missing_before-missing_after
print(filled_data)
#-----------------------
life_expectancy=pd.read_csv(r"C:\Users\fey_b\OneDrive\Masaüstü\veri madenciliği\veri madenciliği 6.ders\\API_SP.DYN.LE00.IN_DS2_en_csv_v2_252655.csv",skiprows=4) #4 boşluk bırakmak için kullanılır.(satır atlama)
selected_life=life_expectancy.loc[:,columns].copy()
for y in years:
    life_expectancy.loc[:,y]=pd.to_numeric(life_expectancy[y], errors='coerce')
print(life_expectancy.head())
print(filled_data.head())

gdp=filled_data.copy()
gdp=gdp.rename(columns={year: f"GDP_{year}" for year in years})
life=selected_life.copy()
life=life.rename(columns={year: f"Life_{year}" for year in years})
print(life.head())
print(gdp.head())

aggregated_data=pd.merge( #birleştirmek için kullanılır.
    gdp,
    life,
    on=["Country Name", "Country Code"],
    how="inner" #kesişen satırları bulmak için kullanırız.
)
print(aggregated_data.head())

print(gdp.shape[0])
print(life.shape[0])
print(aggregated_data.shape[0])
print(gdp.shape[0]-aggregated_data.shape[0])
plt.scatter(aggregated_data["GDP_2020"],aggregated_data["Life_2020"])
plt.xlabel("GDP verisi") #alttan yazı yazar.
plt.ylabel("Yaşam süresi belirtisi") #tablonun yanından yazı yazar.
plt.title("GDP-Yaşam süresi ilişkisi") #üstten yazı yazar.
plt.show()

