import os,bisect as b
p=os.listdir('/input')[0];a=map(int,open('/input/'+p).read().split()[1:])
f=open(f'/output/{p[:-2]}out','w')
for n in a:
 t=[]
 for x in map(next,[a]*n):i=b.bisect_left(t,x);t[i:i+1]=x,
 print(len(t),file=f)