s = input().replace(" ", "")
count = 0
max_count = 0
start = 0
pos = 0
for i in range(len(s)):
  if s[i] == '0':
     count += 1
     if count == 1:
       pos = i + 1
     if count > max_count:
       max_count = count
       start = pos
  else:
   count = 0
if max_count == 0:
 print("all lit")
else:
   print(max_count, start)
