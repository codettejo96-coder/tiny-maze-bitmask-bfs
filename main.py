
import os
import re
T, = os.listdir('/input')
rows = open('/output/'+T[:-2]+'out','w')
for value in re.split('\d+', open('/input/'+T).read())[3::2]:
  d, node, i = sum((count>',')<<value for value, count in enumerate(value)),1<<value.find('S'),0
  while node and not node>>value.find('E')&1:d-= node; node= (node>>value.find('\n',1)|node<<value.find('\n',1)|node<<1|node>> 1)&d; i += 1
  print(node and i or -1, file = rows)