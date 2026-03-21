import torch

"""
cat()       不改變維度 拼接張量 除了拼接的那個維度外 其他維度必須保持一致
stack()     會改變維度 拼接張量 所有維度都必須保持一致
"""

t1 = torch.randint(1,10,(2,3))
print(f"t1:{t1} , shape: {t1.shape}")

t2 = torch.randint(1,10,(2,3))
print(f"t2:{t2} , shape: {t2.shape}")

# t3 = torch.cat((t1,t2),dim=1)
# print(f"t3:{t3} , shape: {t3.shape}")

t4 = torch.stack((t1,t2))
print(f"t4:{t4} , shape: {t4.shape}")