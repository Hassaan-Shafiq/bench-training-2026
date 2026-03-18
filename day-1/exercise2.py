

def grade_classifier(score):
    if(score >= 90):
        return "Distinction"
    elif score >= 60 and score <= 89:
        return "pass"
    else:
        return "Fail"

#grade_classifier(55)

scores = [45,72,91,60,38,85]

for i in scores:
    result = grade_classifier(i)
    print(result)



