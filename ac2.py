from datetime import date,time,datetime
#calling the today
#function of date class
today=date.today()
now=datetime.now()
print("todays date is",today)
print("\nCurrent Date and time is",now)
# printing dates componenets
print("\nDate components",today.year,today.month,today.day)