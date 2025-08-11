s = "stressed"

result = ""
for i in range(len(s)-1, -1, -1):
  result += s[i]
print(result)

reversed_text = s[::-1] # スライスを使える
print(reversed_text)