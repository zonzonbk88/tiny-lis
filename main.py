import os
from bisect import*
n=os.listdir('/input')[0]
a=[*map(int,open('/input/'+n).read().split())]
p=1;o=''
while p<len(a):
 m=a[p];p+=1;t=[]
 for x in a[p:p+m]:
  j=bisect_left(t,x)
  t[j:j+1]=[x]
 p+=m;o+=f'{len(t)}\n'
open('/output/'+n[:-2]+'out','w').write(o)
