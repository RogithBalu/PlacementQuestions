n=int(input())
top="none"
best=-1
for i in range(n):
  row=input().split()
  name=row[0]
  m=[]
  for j in range(1,6):
     m.append(int(row[j]))
  fail=0
  fval=0
  tot=0
  for x in m:
   tot+=x
   if x<35:
     fail+=1
     fval=x
  ok=False
  if fail==0:
    res="PASS"
    ok=True
  elif fail==1 and fval>=30:
     tot+=35-fval
     res="PASS (Grace)"
     ok=True
  else:
   res="FAIL"
  print(name+":","Total",str(tot)+",",res)
  if ok and tot>best:
    best=tot
    top=name
print("Topper:",top)
