import torch

torch.manual_seed(24)
t1 = torch.randint(1,10,(5,5))

print(t1)