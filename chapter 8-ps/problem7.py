def rem(l, word):
    n = []
    for item in l:
        if not(item==word):
            n.append(item.strip(word))
        
    return n
    
l = ["Ankit", "Raja","muna","Sumit", "an", "Rohan"]
print(rem(l, "an"))