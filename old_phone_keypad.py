lens=[3,3,3,3,3,4,3,4]
d={" ":"0"}
ch=ord("a")
for i in range(8):
   k=str(i+2)
   for j in range(1,lens[i]+1):
     d[chr(ch)]=k*j
     ch+=1
s=input().lower()
out=[]
t=0
prev=""
for c in s:
  p=d[c]
  out.append(p)
  if p[0]==prev:
     t+=2
  t+=len(p)
  prev=p[0]
print(*out)
print(t)
