"""
n-gramを作る関数
"""
def ngram(sequence, n):
  return [sequence[i:i+n] for i in range(len(sequence)-n+1)]

sentence = "I am an NLPer"

# 文字のtri-gram
char = sentence.replace(" ","") # 空白を除去して1つの文字列に
print(ngram(char, 3))

# 単語のbi-gram
word = sentence.split(" ") # 空白で分割して単語単位で格納
print(ngram(word, 2))