import os;from bisect import*
os.makedirs('/output',exist_ok=1)
f=os.listdir('/input')[0]
a=list(map(int,open('/input/'+f).read().split()))
t=a[0];i=1;o=[]
for _ in range(t):
 n=a[i];i+=1;s=[]
 for x in a[i:i+n]:
  j=bisect_left(s,x);s[j:j+1]=[x]
 i+=n;o+=str(len(s)),
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
