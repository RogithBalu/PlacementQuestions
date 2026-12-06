n=int(input())
total=0
for i in range(n):
  name,a,b=input().split()
  a=int(a)
  b=int(b)
  if b<a:
     print(name+": INVALID")
  else:
   days=b-a
   fine=0
   if days>14:
     if days<=21:
       fine=(days-14)*2
     else:
        fine=14+(days-21)*5
   if fine>100:
     fine=100
   print(name+":",days,"days, fine",fine)
   total+=fine
print("Collected:",total)
