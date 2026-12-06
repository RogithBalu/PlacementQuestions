t=int(input())
for j in range(t):
  old=input()
  a=list(old)
  i=len(a)-2
  while i>=0 and a[i]>=a[i+1]:
     i-=1
  if i==-1:
   print("NO UPGRADE")
  else:
    k=len(a)-1
    while a[k]<=a[i]:
      k-=1
    a[i],a[k]=a[k],a[i]
    a[i+1:]=a[i+1:][::-1]
    new="".join(a)
    print(new,int(new)-int(old))
