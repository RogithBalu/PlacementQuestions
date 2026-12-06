a=input().split()
over=1
oruns=0
balls=0
tot=0
w=0
for x in a:
  if x=="Wd" or x=="Nb":
     oruns+=1
     tot+=1
  elif x=="W":
   w+=1
   balls+=1
  else:
     r=int(x)
     oruns+=r
     tot+=r
     balls+=1
  if balls==6:
      print("Over",str(over)+":",oruns,"runs, Score",str(tot)+"/"+str(w))
      over+=1
      oruns=0
      balls=0
if balls>0:
   print("Over",over,"("+str(balls),"balls):",oruns,"runs, Score",str(tot)+"/"+str(w))
