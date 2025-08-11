s1 = "パトカー"
s2 = "タクシー"
list1 = [i for i in s1]
list2 = [i for i in s2]

s3 = ""
for i in range(len(list1)):
  s3 += list1[i] + list2[i]
print(s3)

# zip & joinを使う方法
result = ''.join(a + b for a, b in zip(s1, s2)) 
print(result)