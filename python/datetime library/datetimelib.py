import datetime as dt
tday = dt.date.today()
print(tday)
print(tday.weekday())
print(tday.isoweekday())
tdelta = dt.timedelta(days=7)
print(tday + tdelta)
bday = dt.date(2027,1,7)
till_day = bday - tday
print(till_day)
