
import random

jobs = [
    [(0, 3), (1, 2), (2, 2)],
    [(1, 2), (2, 4), (0, 1)],
    [(2, 4), (0, 3), (1, 2)]
]

ants, iterations = 10, 50
alpha, beta, rho, Q = 1, 2, 0.5, 100
pheromone = [1.0] * len(jobs)
best, best_time = None, float("inf")

for _ in range(iterations):
    results = []

    for _ in range(ants):
        done = [0] * len(jobs)
        jt, mt = [0] * len(jobs), [0] * 3
        schedule = []

        while any(done[i] < len(jobs[i]) for i in range(len(jobs))):
            choices = [(i, *jobs[i][done[i]])
                       for i in range(len(jobs))
                       if done[i] < len(jobs[i])]

            weights = [(pheromone[i] ** alpha) *
                       ((1 / t) ** beta) for i, m, t in choices]
            i, m, t = random.choices(choices, weights=weights)[0]

            start = max(jt[i], mt[m])
            end = start + t
            schedule.append((i, m, start, end))
            jt[i], mt[m], done[i] = end, end, done[i] + 1

        makespan = max(jt)
        results.append((schedule, makespan))

        if makespan < best_time:
            best, best_time = schedule, makespan

    pheromone = [p * (1 - rho) for p in pheromone]
    for schedule, time in results:
        for i, m, s, e in schedule:
            pheromone[i] += Q / time

print("Best Makespan:", best_time)
for i, m, s, e in best:
    print(f"Job {i+1}, Machine {m+1}: {s} - {e}")
