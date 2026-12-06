n = int(input())
a = list(map(int,input().split()))
total = sum(a)
if total % n != 0:
  print(-1)
else:
   avg = total // n
   moves = 0
   count = 0
   for i in range(n-1):
     count += a[i] - avg
     moves += abs(count)
   print(moves)
