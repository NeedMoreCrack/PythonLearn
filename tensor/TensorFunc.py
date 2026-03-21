import torch

t1 = torch.tensor([
    [1,2,3],
    [4,5,6]
])
print(t1.max(dim=0))
print(t1.max(dim=1))
print(t1.max())
