import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(I)[0]
L=open(I+'/'+f).readlines()[1:]
o=''
while L:
 R,C=map(int,L.pop(0).split());w=C+1;s=[*'#'*w+''.join(L[:R])+'#'*w];L=L[R:];q={s.index('S')};e=s.index('E');d=0
 while q and e not in q:
  for x in q:s[x]='#'
  q={x+k for x in q for k in(1,-1,w,-w)if s[x+k]>'#'};d+=1
 o+=f'{d if q else-1}\n'
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(o)
