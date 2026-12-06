n=int(input())
a={}
total=0
for i in range(n):
  x,car,time=input().split()
  h,m=map(int,time.split(':'))
  t=h*60+m
  if x=="IN":
     if car in a:
       print(car,"ALREADY INSIDE")
     else:
      a[car]=t
  else:
    if car not in a:
       print(car,"NOT FOUND")
    else:
     mins=t-a[car]
     if mins<=60:
       fine=20
     else:
        fine=20+((mins-60+59)//60)*10
     print(car,"paid",fine,"for",mins,"min")
     total+=fine
     del a[car]
print("Still inside:",len(a))
print("Collected:",total)
