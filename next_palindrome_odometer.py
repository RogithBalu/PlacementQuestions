t = int(input())
for j in range(t):
  n = int(input())
  km = 0
  while True:
     n = (n + 1) % 1000000
     km += 1
     s = str(n).zfill(6)
     flag = True
     for i in range(3):
       if s[i] != s[5-i]:
        flag = False
        break
     if flag:
      print(s, km)
      break
