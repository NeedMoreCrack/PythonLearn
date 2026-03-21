import torch

"""
reshape()       在不改變張量內容的前提下 對其形狀做改變
unsqueeze()     在指定的軸上增加一個(1)維度 升維
squeeze()       刪除所有為1的維度 降維
transpose()     一次只能交換2個維度
permute()       一次可以同時交換多個維度
view()          只能修改連續張量的形狀  連續張量 = 內村中存儲的順序 和 在張量中顯示的順序相同
contiguous()    把不連續的張量 變成 連續的張量 基於張量中顯示的順序 修改內存中的存儲順序
is_contiguous() 判斷張量是否連續
"""

torch.manual_seed(24)

t1 = torch.randint(1,10,(2,3))
print(f"t1:{t1} , shape: {t1.shape}, row: {t1.shape[0]}, col: {t1.shape[1]}")
#
# t2 = t1.unsqueeze(0)
# print(f"t2:{t2} , shape: {t2.shape}")
#
# t3 = t1.unsqueeze(1)
# print(f"t3:{t3} , shape: {t3.shape}")
#
# t4 = t1.unsqueeze(2)
# print(f"t4:{t4} , shape: {t4.shape}")