cap=int(input())
n=int(input())
w=list(map(int,input().split()))
c=0
tot=0
for i in range(n):
  if tot+w[i]<=cap:
     tot+=w[i]
     c+=1
  else:
   break
if c==n:
 print("ALL IN",tot)
else:
   print(c,tot,"WAITING",n-c)
