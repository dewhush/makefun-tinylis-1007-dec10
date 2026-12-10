import bisect,glob
for f in glob.glob('/input/*'):
 o=open('/output/'+f[7:-3]+'.out','w');a=[*map(int,open(f).read().split())][1:]
 while a:
  t=[]
  for x in a[1:-~a[0]]:
   j=bisect.bisect_left(t,x);t[j:j+1]=[x]
  o.write(f'{len(t)}\n');a=a[-~a[0]:]