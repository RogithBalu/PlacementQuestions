n = int(input())
a = input().split()
seen = {}
left = 0
start = 0
long = 0
for i in range(n):
  word = a[i].lower()
  if word in seen and seen[word] >= left:
     left = seen[word] + 1
  seen[word] = i
  if i-left+1 > long:
   long = i-left+1
   start = left
print(long)
print(*a[start:start+long])
