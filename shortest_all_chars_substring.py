s = input()
types = len(set(s))
d = {}
left = 0
start = 0
long = len(s)
for i in range(len(s)):
  if s[i] not in d:
     d[s[i]] = 0
  d[s[i]] += 1
  while len(d) == types:
   if i-left+1 < long:
     long = i-left+1
     start = left
   d[s[left]] -= 1
   if d[s[left]] == 0:
      del d[s[left]]
   left += 1
print(long,start+1)
print(s[start:start+long])
