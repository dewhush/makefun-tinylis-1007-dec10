import bisect,glob
for f in glob.glob('/input/*'):
 o=open('/output/'+f[7:-3]+'.out','w');a=[*map(int,open(f).read().split())][1:]
 while a:
  u=[]
  for x in a[1:-~a[0]]:
   j=bisect.bisect_left(u,x);u[j:j+1]=[x]
  o.write(f'{len(u)}\n');a=a[-~a[0]:]