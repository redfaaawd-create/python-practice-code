
n_k = input().split()
n = int(n_k[0])
k = int(n_k[1])
scores_input = input().split()
scores = []

for i in range(n):
    scores.append(int(scores_input[i]))

kth_score = scores[k - 1]

advancers = 0
for score in scores:
    if score >= kth_score and score > 0:
        advancers += 1

print(advancers)