p=int(input())
n=int(input())
a=input().split()
seen=[]
prev=""
big=""
lost=0
turn=0
why=""
for i in range(n):
  w=a[i].lower()
  pl=(i%p)+1
  if len(w)<3:
     lost=pl
     turn=i+1
     why="TOO SHORT"
     break
  if i>0 and w[0]!=prev[-1]:
   lost=pl
   turn=i+1
   why="WRONG START"
   break
  if w in seen:
      lost=pl
      turn=i+1
      why="REPEATED"
      break
  seen.append(w)
  prev=w
  if len(a[i])>len(big):
    big=a[i]
if lost!=0:
 print("Player",lost,"loses at turn",str(turn)+":",why)
else:
   print("No one lost. Longest word:",big)
