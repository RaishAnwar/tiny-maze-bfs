import os
f,=os.listdir('/input')
a=open('/input/'+f).read().split()[1:]
w=open('/output/'+f[:-2]+'out','w').write
while a:
 R,C=map(int,a[:2]);g='#'.join(['#'*C,*a[2:R+2],'#'*C]);a=a[R+2:];d={g.find('S'):0};q=[*d]
 for x in q:
  for n in x-1,x+1,x+~C,x-~C:
   if g[n]>'#'and n not in d:d[n]=d[x]+1;q+=n,
 w(f"{d.get(g.find('E'),-1)}\n")