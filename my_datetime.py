import datetime

now = datetime.datetime.now()

print(now.year) #kuvab ainult praeguse aasta
print(now.month) #kuvab kuu
print(now.day) #kuvab kuupäeva
print(now.hour) #kuvab tunnid (0-23)

weekday = now.strftime("%A")
print(weekday)

