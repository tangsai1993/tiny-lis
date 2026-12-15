from os import listdir as L
from bisect import bisect_left as B
for f in L('/input'):
 if f.endswith('.in'):
  d=list(map(int,open('/input/'+f).read().split()));o=[];i=1
  for _ in[0]*d[0]:
   n=d[i];i+=1;t=[]
   for x in d[i:i+n]:
    j=B(t,x)
    if j<len(t):t[j]=x
    else:t+=x,
   i+=n;o+=len(t),
  open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o))+'\n')
