import random

# Calculate fluid drag
def fitness(x):
    return 0.5 * 1.225 * x[1] * x[0]**2


# Create wolves: [velocity, area]
wolves = [[random.uniform(1, 10), random.uniform(1, 5)]
          for _ in range(6)]

for t in range(20):

    # Select Alpha, Beta and Delta
    wolves.sort(key=fitness)
    alpha, beta, delta = wolves[:3]

    # Control parameter
    a = 2 * (1 - t / 20)

    new_wolves = []

    for wolf in wolves:
        new_pos = []

        # Update using Alpha, Beta and Delta
        for i in range(2):
            positions = []

            for leader in [alpha, beta, delta]:
                r1, r2 = random.random(), random.random()
                A = 2 * a * r1 - a
                C = 2 * r2

                D = abs(C * leader[i] - wolf[i])
                positions.append(leader[i] - A * D)

            # Average the three leader positions
            new_pos.append(sum(positions) / 3)

        # Keep values within limits
        new_pos[0] = max(1, min(10, new_pos[0]))
        new_pos[1] = max(1, min(5, new_pos[1]))

        new_wolves.append(new_pos)

    wolves = new_wolves


# Display best solution
wolves.sort(key=fitness)
best = wolves[0]

print("Best Velocity:", round(best[0], 2))
print("Best Area:", round(best[1], 2))
print("Minimum Drag:", round(fitness(best), 2))
