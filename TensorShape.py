import torch

torch.manual_seed(24)

t1 = torch.randint(1,10,(2,3))

print(f"t1:{t1} , shape: {t1.shape}, row: {t1.shape[0]}, col: {t1.shape[1]}")

t2 = t1.unsqueeze(0)
print(f"t2:{t2} , shape: {t2.shape}")

t3 = t1.unsqueeze(1)
print(f"t3:{t3} , shape: {t3.shape}")

t4 = t1.unsqueeze(2)
print(f"t4:{t4} , shape: {t4.shape}")

