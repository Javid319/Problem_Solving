days=["Thursday","Friday","Saturday","Sunday","Monday","Tuesday","Wednesday"]
month_days=[31,28,31,30,31,30,31,31,30,31,30,31]
date,month=input().split("/")
date=int(date)
month=int(month)
cal=0
if date<=31 and month <=12:
    if date<=month_days[month-1]:
        
        total_days=sum(month_days[:month-1])+date
        cal=total_days%7-1
        dayy=days[cal]
        if dayy=="Sunday" or dayy=="Saturday":
            print(dayy,"Day",total_days,"Holiday")
        else:
            print(dayy,"Day",total_days,"Working")

    else:
        print("Invalid Date")




