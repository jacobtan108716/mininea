with open("scores.txt", "rt") as filehandletest:
    contentoffile = filehandletest.read()
    contentoffile = contentoffile.split("\n")
    if len(contentoffile) == 0:
        print ("no score")


def findmaximumscore(inputlist):
    for scorelog in inputlist:
        highest_score = math.inf
        highest_name = ""

        if int(scorelog.split("+")[1]) < highest_score:
            highest_score = scorelog.split("+")[1]
            highest_name = scorelog.split("+")[0]

    
    return (highest_name + " has the best score at " + highest_score + " seconds.")

print (findmaximumscore(contentoffile))