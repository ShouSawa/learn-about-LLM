import numpy as np
s = "パタトクカシーー"
list = list(s)

result = ""
for i in range(1,5):
  result += list[i*2-1]
print(result)

result = s[1::2][:4]  # 偶数番目から開始し、最初の4文字を取得
print(result)
