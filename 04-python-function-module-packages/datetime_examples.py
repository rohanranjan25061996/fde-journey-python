from datetime import datetime, date

current_time = datetime.now()
print("Current Date and Time", current_time)

current_date = date.today()
print("Today's Date: ", current_date)

current_for_custom_time = datetime.now()
formatte_date = current_for_custom_time.strftime("%d/%m/%Y")
print(formatte_date)