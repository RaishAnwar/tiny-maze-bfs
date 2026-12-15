import os;s, =os.listdir('/input');r=open('/output/'+s[:-2]+'out', 'w');s=open('/input/'+s).read().split()[1:]
while s:
 c, n = map(int, s[:2]);rows = '#'.join(s[2:c+2])+'#'*-~n;s = s[c+2:];i = {rows.find('S'):0};c = [*i]
 for a in c:
  for b in a-1, a-~n, a+~n, a+1:
   if rows[b] > '#' and b not in i:i[b] = i[a]+1;c.append(b)
 print(i.get(rows.find('E'),-1), file=r)