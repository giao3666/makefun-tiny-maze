from glob import*
for p in glob('/input/*'):
 d=open(p).read().split()[1:];o=''
 while d:
  r=int(d[0]);w=len(d[2])+1;s='#'.join(d[2:2+r]+['#'*w]);d=d[2+r:];v={s.find('S'):0};q=list(v)
  for x in q:
   for y in x-1,x+1,x-w,x+w:
    if(s[y]!='#')>(y in v):v[y]=v[x]+1;q+=[y]
  o+=f"{v.get(s.find('E'),-1)}\n"
 open('/output'+p[6:-2]+'out','w').write(o)