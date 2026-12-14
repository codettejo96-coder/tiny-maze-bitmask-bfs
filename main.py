import os
import re
name = os.listdir('/input')[0]
rows = open('/output/'+name[:-2]+'out','w')
for row in re.split('\d+', open('/input/'+name).read())[3::2]:
  n,end,i,a,o=row.find('\n',1),1<<row.find('E'),1<<row.find('S'),0, sum((line>')')<<number for number, line in enumerate(row))
  while i and not i&end:o-=i;i=(i<<n|i+i|i>>n|i>>1)&o;a+=1
  print(i and a or -1, file=rows)