items = int(input())
cap = int(input())
ans = items // cap
if items%cap!=0:    #boxes = (items + capacity -1)
    ans+=1
print(ans)
