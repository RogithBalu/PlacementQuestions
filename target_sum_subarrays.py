n, b = map(int,input().split())
a = list(map(int,input().split()))
d = {0:1}
total = 0
count = 0
long = 0
for i in range(n):
  total += a[i]
  if total-b in d:
     count += d[total-b]
  if total not in d:
   d[total] = 0
  d[total] += 1
  if total == b:
    length = i+1
  else:
     length = 0
  for j in d:
   if j == total-b:
     length = max(length, 1)
if count == 0:
 print("NO STREAK")
else:
   print(count,long)
