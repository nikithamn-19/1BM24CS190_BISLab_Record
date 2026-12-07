
import random

# Product details
products = ["Rice", "Sugar", "Milk", "Oil"]
demand = [10, 8, 15, 5]
holding = [2, 3, 2, 4]
shortage = [10, 10, 10, 10]

# Parameters
POP = 10
GEN = 50
MUTATION = 0.1

# Generate random population
population = [[random.randint(1, 30) for _ in products]
              for _ in range(POP)]

# Fitness function
def fitness(chromosome):
    cost = 0
    for i in range(len(products)):
        cost += holding[i] * max(0, chromosome[i] - demand[i])
        cost += shortage[i] * max(0, demand[i] - chromosome[i])
    return 1 / (1 + cost)

# Evolution process
for g in range(GEN):

    population.sort(key=fitness, reverse=True)

    new_pop = [population[0]]  # Keep best solution

    while len(new_pop) < POP:
        p1 = random.choice(population[:5])
        p2 = random.choice(population[:5])

        # Crossover
        point = random.randint(1, 3)
        child = p1[:point] + p2[point:]

        # Mutation
        for i in range(4):
            if random.random() < MUTATION:
                child[i] = random.randint(1, 30)

        new_pop.append(child)

    population = new_pop

# Best solution
best = max(population, key=fitness)

print("Best Inventory Plan:")
for i in range(4):
    print(products[i], ":", best[i], "units")

print("Best Fitness:", round(fitness(best), 4))
print("Minimum Cost:", round(1 / fitness(best) - 1, 2))
