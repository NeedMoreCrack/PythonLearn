import torch
from numpy.ma.core import mean

# t1 = torch.tensor([1,2,3])
# t2 = torch.tensor([4,5,6])
#
# t3 = t1 @ t2
# print(t3)

t1 = torch.tensor([1,3,5],dtype=torch.float)
result = torch.mean(t1)
print(result)

