# import csv

# with open("weather_data.csv") as f:
#     data = csv.reader(f)
#     temp = []
#     for row in data:
#         if row[1] != 'temp':
#             temp.append(row[1])
#     print(temp)


# import pandas

# data = pandas.read_csv("weather_data.csv")
# data2 = data.mean(numeric_only=True)
# print(data2)


# df = pandas.DataFrame(data)
# print(df.max())

# print(data[data.temp == data.temp.max()])

# monday = data.day == 'Monday'
# monday_temp = monday.temp[0]
# monday_f = (monday_temp * 9/5) + 32 
# print(monday_f)



import csv
import pandas as pd

d = pd.read_csv("2018.csv")
data = pd.DataFrame(d)

gray_s = len(data[data["Primary Fur Color"] == "Gray"])
print(gray_s)
red_s = len(data[data["Primary Fur Color"] == "Cinnamon"])
print(red_s)
black_s = len(data[data["Primary Fur Color"] == "Black"])
print(black_s)



