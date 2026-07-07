lst=[1]

maxx=lst[1]
second_max=lst[0]

def second_highest():
    if len(lst)<2:
        print("list has only one element")
    return lst
    else:
        for i in range(len(lst)):
            if lst[i]>maxx:
                second_max = maxx
                maxx=lst[i]
        print(second_max)

