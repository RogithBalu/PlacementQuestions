r,s=map(int,input().split())
n=int(input())
g=[]
for i in range(r):
  g.append(["."]*s)
for i in range(n):
  a=input().split()
  if a[0]=="BOOK":
    row=a[1]
    st=int(a[2])
    cnt=int(a[3])
    ri=ord(row)-ord("A")
    ok=True
    if ri<0 or ri>=r or st<1 or cnt<1 or st-1+cnt>s:
       ok=False
    else:
     for j in range(st-1,st-1+cnt):
       if g[ri][j]!=".":
        ok=False
        break
    if ok:
      for j in range(st-1,st-1+cnt):
       g[ri][j]="X"
      print("BOOKED",row+str(st),"to",row+str(st+cnt-1))
    else:
     print("FAILED")
  else:
   cnt=int(a[1])
   found=False
   for ri in range(r):
     c=0
     for j in range(s):
       if g[ri][j]==".":
        c+=1
        if c==cnt:
          st=j-cnt+1
          for k in range(st,st+cnt):
           g[ri][k]="X"
          rn=chr(ord("A")+ri)
          print("BEST",rn+str(st+1),"to",rn+str(st+cnt))
          found=True
          break
       else:
        c=0
     if found:
       break
   if not found:
     print("HOUSEFULL")
for i in range(r):
  print(chr(ord("A")+i),"".join(g[i]))
