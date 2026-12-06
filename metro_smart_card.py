bal=int(input())
n=int(input())
done=0
blk=0
spent=0
for i in range(1,n+1):
  u,v,h=map(int,input().split())
  fare=10+2*abs(v-u)
  if (h>=8 and h<=10) or (h>=17 and h<=19):
     fare+=5
  if bal>=fare:
   bal-=fare
   spent+=fare
   done+=1
   print("Trip",str(i)+":",fare,"| Balance",bal)
  else:
      blk+=1
      print("Trip",str(i)+": BLOCKED (need",str(fare)+", have",str(bal)+")")
print("Done",str(done)+", Blocked",str(blk)+", Spent",spent)
