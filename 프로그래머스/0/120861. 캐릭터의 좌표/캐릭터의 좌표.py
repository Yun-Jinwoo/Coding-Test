def solution(ki, br):
    #     x,y
    po = [0,0]
    for i in range(len(ki)):
        if ki[i] == "left":
            po[0] -= 1
        if ki[i] == "right":
            po[0] += 1
        if ki[i] == "down":
            po[1] -= 1
        if ki[i] == "up":
            po[1] += 1
        if po[0] >= (br[0] - 1) // 2 :
            po[0] = (br[0] - 1) // 2
        if po[0] <= 0 - ((br[0] - 1) // 2) :
            po[0] = 0 - ((br[0] - 1) // 2)
        if po[1] >= (br[1] - 1) // 2 :
            po[1] = (br[1] - 1) // 2
        if po[1] <= 0 - ((br[1] - 1) // 2) :
            po[1] = 0 - ((br[1] - 1) // 2)

    return po