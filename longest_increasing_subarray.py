n = int(input())
a = list(map(int,input().split()))
count = 1
max_count = 1
start = 1
pos = 1
for i in range(1,n):
  if a[i] > a[i-1]:
     count += 1
  else:
   count = 1
   pos = i+1
  if count > max_count:
      max_count = count
      start = pos
print(max_count,start)
