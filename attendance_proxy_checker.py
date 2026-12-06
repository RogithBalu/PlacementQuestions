n = int(input())
a = list(map(int,input().split()))
proxy = 0
for i in range(len(a)):
  if a[i] < 1 or a[i] > n:
     proxy += 1
  elif a.count(a[i]) > 1:
   proxy += 1
   a[i] = -1
absent = []
for i in range(1,n+1):
   if i not in a:
     absent.append(i)
if len(absent) == 0:
 print("Absent: none")
else:
   print("Absent:",*absent)
print("Proxy:",proxy)
