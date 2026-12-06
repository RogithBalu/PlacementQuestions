a=input().upper().split()
menu=["T","C","S","V","P"]
name=["Tea","Coffee","Samosa","Vada","Puff"]
price=[10,15,12,8,20]
total=0
invalid=0
for i in range(5):
  count=a.count(menu[i])
  if count>0:
     amount=count*price[i]
     print(name[i],"x",count,"=",amount)
     total+=amount
for i in a:
   if i not in menu:
     invalid+=1
print("Invalid codes:",invalid)
print("Total:",total)
