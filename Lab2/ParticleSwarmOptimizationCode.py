
import random

# Water quality parameters:
# pH, turbidity, dissolved oxygen (DO)
data = [
    [7.0, 2, 8],
    [6.8, 3, 7],
    [8.5, 15, 3],
    [7.2, 4, 9]
]

# Target water quality scores (example values)
target = [90, 85, 30, 88]

particles = 10
iterations = 50

# Initialize particle positions and velocities
position = [[random.random() for _ in range(3)]
            for _ in range(particles)]
velocity = [[random.uniform(-0.1, 0.1) for _ in range(3)]
            for _ in range(particles)]

pbest = [p[:] for p in position]

def fitness(weights):
    error = 0
    for x, y in zip(data, target):
        prediction = sum(a * b for a, b in zip(x, weights))
        error += (prediction - y) ** 2
    return error / len(data)

pbest_score = [fitness(p) for p in position]
gbest = pbest[pbest_score.index(min(pbest_score))][:]
gbest_score = min(pbest_score)

# PSO optimization
for _ in range(iterations):
    for i in range(particles):

        score = fitness(position[i])

        if score < pbest_score[i]:
            pbest[i] = position[i][:]
            pbest_score[i] = score

        if score < gbest_score:
            gbest = position[i][:]
            gbest_score = score

        for j in range(3):
            r1, r2 = random.random(), random.random()

            velocity[i][j] = (
                0.7 * velocity[i][j]
                + 1.5 * r1 * (pbest[i][j] - position[i][j])
                + 1.5 * r2 * (gbest[j] - position[i][j])
            )

            position[i][j] += velocity[i][j]

print("Best weights:", gbest)
print("Best fitness (MSE):", round(gbest_score, 2))
