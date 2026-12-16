def solution(emergency):
    before = emergency[:]
    emergency.sort(reverse=True)
    
    ans = []
    
    for i in before:
        ans.append(emergency.index(i) + 1)
        
    return ans




def solution(emergency):
    emergencyi = emergency.copy()
    emergencyi = sorted(emergencyi, reverse = True)
    i2 = 0
    conversionlist = []
    for i in range(len(emergency)):
        conversionlist.append(0)
    
    for i in range(len(emergencyi)):
        i2 = 0
        while i2 < len(emergency):
            if emergencyi [i] != emergency[i2]:
                i2 += 1
            else:
                conversionlist[i2] = i + 1
                break

    return conversionlist