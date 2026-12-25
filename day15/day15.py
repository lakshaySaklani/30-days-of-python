from datetime import datetime, date
# Get the current day, month, year, hour, minute and timestamp from datetime module
now = datetime.now()
t = now.strftime('%d, %m, %Y, %H, %M') + f' and {now.timestamp()}'

# Format the current date using this format: "%m/%d/%Y, %H:%M:%S")
t1 = now.strftime("%m/%d/%Y, %H:%M:%S")

# Today is 5 December, 2019. Change this time string to time.
time_string = 'Today is 5 December, 2019.'
time = datetime.strptime(time_string, 'Today is %d %B, %Y.')

# Calculate the time difference between now and new year.
new_year = date(year=2027, month=1, day=1)
today = date(year=2026, month=12, day=25)
time_left_for_new_year = new_year - today

# Calculate the time difference between 1 January 1970 and now.
start_date = date(year=1970, month=1, day=1)
time_diff = today - start_date