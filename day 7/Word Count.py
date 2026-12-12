sen = input()
count = 0
ind_word = False
for ch in sen:
  if ch != " " and ch!='\t':
    if ind_word == False:
      count += 1
      ind_word = True
  else:
    ind_word = False

print(count)
