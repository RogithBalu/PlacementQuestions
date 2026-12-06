d, m = map(int, input().split('/'))
days = [31,28,31,30,31,30,31,31,30,31,30,31]
week = ["Thursday","Friday","Saturday","Sunday","Monday","Tuesday","Wednesday"]
if m < 1 or m > 12 or d < 1 or d > days[m-1]:
  print("Invalid Date")
else:
   n = sum(days[:m-1]) + d
   day = week[(n-1)%7]
   if day == "Saturday" or day == "Sunday":
    print(day, "Day", n, "Holiday")
   else:
      print(day, "Day", n, "Working")
