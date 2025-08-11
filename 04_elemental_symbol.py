sentence = "Hi He Lied Because Boron Could Not Oxidize Fluorine. New Nations Might Also Sign Peace Security Clause. Arthur King Can."

sentenceList = [word.strip('.') for word in sentence.split()] # 文を単語ごとに分割

firstWord = [1,5, 6, 7, 8, 9, 15, 16, 19]

dict = {}
for i in enumerate(sentenceList, start=1): # iを,iとwordの2変数に分けることも可能
  if i[0] in firstWord:
    dict[i[0]] = i[1][:1]
  else:
    dict[i[0]] = i[1][:2]
print(dict)