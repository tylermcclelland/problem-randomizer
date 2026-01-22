import random
a = open('') #add da file

problem_list = []

while True:
    prob = a.readline()
    if not prob:
        break
    problem_list.append(prob)

random.shuffle(problem_list)
i = 0
for problem in problem_list:
    print(i,": ",problem)
    i += 1
    input()



