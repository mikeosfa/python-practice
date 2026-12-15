from collections import Counter

def get_top_3():
    with open("list.txt", "r") as f:
        numbers = [int(line.strip()) for line in f if line.strip()]

    top_3 = Counter(numbers).most_common(3)
    return top_3    

def get_bottom_3():
    with open("list.txt", "r") as f:
        numbers = [int(line.strip()) for line in f if line.strip()]

    bottom_3 = Counter(numbers).most_common()[:-4:-1]
    return bottom_3    
#print(get_top_3())
#print ("product of top 3 numbers:", get_top_3()[0][0] * get_top_3()[1][0] * get_top_3()[2][0])
print ("product of bottom 3 numbers:", get_bottom_3()[0][0] * get_bottom_3()[1][0] * get_bottom_3()[2][0])