import time

# 1 = Car, 0 = Empty road
road = [1, 0, 1, 0, 0, 1, 0, 0]

for step in range(5):
    print("Step", step + 1, ":", road)

    # New road for simultaneous update
    new_road = [0] * len(road)

    for i in range(len(road)):
        if road[i] == 1:
            # Move forward if the next cell is empty
            if i < len(road) - 1 and road[i + 1] == 0:
                new_road[i + 1] = 1
            else:
                new_road[i] = 1

    road = new_road
    time.sleep(1)
