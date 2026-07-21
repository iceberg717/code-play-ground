from datetime import datetime,date,timedelta
d = date.today()
b = int(input("enter birthday: "))
m = int(input("enter birthmonth: "))
y = int(input("enter birthyear: "))
birthday = date(y,m,b)
year = d.year-birthday.year
month = d.month-birthday.months
day = d.day-d.month
if(birthday.month > d.month):
    year -= 1
    month = 12 + month 
if(birthday.day > d.day):
    if(m==1 or m==3 or m==5 or m==7 or m==8 or m==10 or m==12):
        day = 31 + day
    elif(m==2 and year%4==0):
        day = 29 + day
    elif(m==2):
        day = 28 + day
    elif(m==4 or m==6 or m==9 or m==11):
        day = 30 + day
print(f"you are {year} years, {month} months old and {day} days old")

