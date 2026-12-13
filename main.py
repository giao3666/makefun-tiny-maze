import glob
f,=glob.glob('/input/*')
t=open(f).read().split();i=1
o=open('/output'+f[6:-2]+'out','w')
for r in[0]*int(t[0]):
 r,m=map(int,t[i:i+2]);m+=1;i+=r+2
 g=[*('#'.join(t[i-r:i])+'#'*m)];s,e=map(g.index,'SE')
 g[e]='.';g[s]=0;f=[s]
 for p in f:
  for n in p-1,p+1,p-m,p+m:
   if g[n]=='.':g[n]=g[p]+1;f+=n,
 print((g[e],-1)[g[e]=='.'],file=o)
