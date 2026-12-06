n=int(input())
d={}
for i in range(n):
  a=input().split()
  op=a[0]
  if op=="OPEN":
    nm=a[1]
    amt=int(a[2])
    if nm not in d and amt>=500:
       d[nm]=amt
       print(nm,"OPENED",amt)
    else:
     print(nm,"CANNOT OPEN")
  elif op=="DEPOSIT":
   nm=a[1]
   amt=int(a[2])
   if nm not in d:
     print(nm,"NO ACCOUNT")
   else:
      d[nm]+=amt
      print(nm,"BALANCE",d[nm])
  elif op=="WITHDRAW":
     nm=a[1]
     amt=int(a[2])
     if nm not in d:
       print(nm,"NO ACCOUNT")
     elif d[nm]-amt<500:
      print(nm,"INSUFFICIENT")
     else:
        d[nm]-=amt
        print(nm,"BALANCE",d[nm])
  elif op=="TRANSFER":
   u=a[1]
   v=a[2]
   amt=int(a[3])
   if u not in d:
     print(u,"NO ACCOUNT")
   elif v not in d:
      print(v,"NO ACCOUNT")
   elif d[u]-amt<500:
    print(u,"INSUFFICIENT")
   else:
       d[u]-=amt
       d[v]+=amt
       print(u,"SENT",amt,"TO",v)
for nm in sorted(d):
  print(nm,d[nm])
