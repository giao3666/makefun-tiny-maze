from glob import*
for p in glob('/input/*'):
 t=open(p).read().split()[1:];o=''
 while t:
  r=int(t[0]);w=len(t[2])+1;s='#'.join(t[2:2+r]+['#'*w]);t=t[2+r:];v={s.index('S'):0};q=[*v]
  for x in q:
   for y in x-1,x+1,x-w,x+w:
    if(s[y]!='#')>(y in v):v[y]=v[x]+1;q+=y,
  o+=f"{v.get(s.index('E'),-1)}\n"
 open('/output'+p[6:-2]+'out','w').write(o)