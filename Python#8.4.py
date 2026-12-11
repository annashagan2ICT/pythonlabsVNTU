import datetime
import time

now = datetime.datetime.now()
local_time = time.localtime()

print("Current date and time:", now)
print("Current year:", now.year)
print("Month of year:", now.strftime("%B"))
print("Week number of the year:", now.strftime("%W"))
print("Weekday of the week:", now.isoweekday())
print("Day of year:", local_time.tm_yday)
print("Day of the month:", now.day)
print("Day of week:", now.strftime("%A"))