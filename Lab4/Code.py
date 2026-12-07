
import random

students = ['A1','A2','A3','B1','B2','B3','C1','C2','C3']

nests = 5
pa = 0.25
iterations = 50
N = len(students)

# 1. Define fitness function
def fitness(seat):
    conflicts = 0
    for i in range(9):
        if i % 3 != 2 and seat[i][0] == seat[i+1][0]:
            conflicts += 1
        if i < 6 and seat[i][0] == seat[i+3][0]:
            conflicts += 1
    return conflicts

# 2 & 3. Initialize parameters and population
population = []
for _ in range(nests):
    seat = students[:]
    random.shuffle(seat)
    population.append(seat)

best = min(population, key=fitness)

# 4 to 7. Evaluate, generate, abandon and iterate
for _ in range(iterations):
    for i in range(nests):

        # 5. Generate new solution using Levy flight
        candidate = population[i][:]
        swaps = min(N, max(1, int(random.paretovariate(1.5))))

        for _ in range(swaps):
            a, b = random.sample(range(N), 2)
            candidate[a], candidate[b] = candidate[b], candidate[a]

        j = random.randrange(nests)

        # 4. Evaluate fitness and replace if better
        if fitness(candidate) < fitness(population[j]):
            population[j] = candidate

    # 6. Abandon worst nests
    population.sort(key=fitness)
    for i in range(max(1, int(pa * nests))):
        population[-(i+1)] = random.sample(students, N)

    current = min(population, key=fitness)
    if fitness(current) < fitness(best):
        best = current[:]

# 8. Output best solution
print("Best Seating Arrangement:")
for i in range(0, N, 3):
    print(best[i:i+3])

print("Minimum Conflicts:", fitness(best))
