words={"good":2,"great":3,"amazing":3,"love":3,"fast":1,"nice":2,"excellent":3,"bad":-2,"terrible":-3,"slow":-1,"hate":-3,"poor":-2,"awfull":-3,"broken":-2}
def analyse(review):
    results=[]
    for word in review.split():
        clean=word.lower().strip(".,!?;:/")
        points=words.get(clean,0)
        if points!=0:
            results.append((clean,points))
        else:
            results.append((clean,0))
    return results
def mood_score(review):
    total=0
    for word,points in analyse(review):
        total=total+points
    return total
def classify(review):
    score=mood_score(review)
    if score>0:
        return"positive"
    elif score<0:
        return"negative"
    else:
        return"neutral"