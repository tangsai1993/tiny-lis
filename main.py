import os
from bisect import bisect_left
for name in os.listdir('/input'):
 if name.endswith('.in'):
  nums=list(map(int,open('/input/'+name).read().split()))
  pos=1
  answers=[]
  # patience piles: piles[k] is the smallest possible tail of length k+1
  for _ in range(nums[0]):
   size=nums[pos];pos+=1
   piles=[]
   for value in nums[pos:pos+size]:
    slot=bisect_left(piles,value)
    if slot<len(piles):piles[slot]=value
    else:piles.append(value)
   pos+=size
   answers.append(len(piles))
  open('/output/'+name[:-2]+'out','w').write('\n'.join(map(str,answers))+'\n')
