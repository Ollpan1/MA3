""" MA3.py

Student:
Mail:
Reviewed by:
Date reviewed:

"""
import random
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
from statistics import mean 
from time import perf_counter as pc


def approximate_pi(n):
    inside_x, inside_y = [], []
    outside_x, outside_y = [], []

    nc = 0
    for _ in range(n):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)

        if x**2 + y**2 <= 1:
            nc += 1
            inside_x.append(x)
            inside_y.append(y)
        else:
            outside_x.append(x)
            outside_y.append(y)

    pi_est = 4 * nc / n

    print(f"n = {n}")
    print(f"π ≈ {pi_est}")

    plt.figure()
    plt.scatter(inside_x, inside_y, color="red", s=1, label="Inside")
    plt.scatter(outside_x, outside_y, color="blue", s=1, label="Outside")
    plt.legend()
    plt.title(f"Monte Carlo approximation of π (n={n})")
    plt.axis("equal")
    plt.savefig(f"pi_{n}.png")
    plt.close()

    return pi_est


def sphere_volume(n, d):
    # generera n punkter i d dimensioner
    points = [
        [random.uniform(-1, 1) for _ in range(d)]
        for _ in range(n)
    ]

    # funktion som testar om punkt ligger i hypersfären
    inside = lambda p: sum(map(lambda x: x**2, p)) <= 1

    # filtrera punkterna som ligger inne
    inside_points = list(filter(inside, points))

    # Monte Carlo‑approximation
    volume_est = (len(inside_points) / n) * (2 ** d)

    print(f"Approx volume for d={d}, n={n}: {volume_est}")
    return volume_est

def hypersphere_exact(n, d):
    return m.pi**(d/2) / m.gamma(d/2 + 1)

#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n, d, np=10):
    with future.ProcessPoolExecutor(max_workers=np) as executor:
        tasks = [executor.submit(sphere_volume, n, d) for _ in range(10)]
        results = [task.result() for task in tasks]

    return mean(results)

#Ex4: parallel code - parallelize actual computations by splitting data

def count_inside(n, d):
    inside = 0
    for _ in range(n):
        point = [random.uniform(-1, 1) for _ in range(d)]
        if sum(x**2 for x in point) <= 1:
            inside += 1
    return inside

def sphere_volume_parallel2(n, d, np=10):
    points_per_process = n // np

    with future.ProcessPoolExecutor(max_workers=np) as executor:
        counts = executor.map(
            count_inside,
            [points_per_process] * np,
            [d] * np
        )

    total_inside = sum(counts)
    volume_est = (total_inside / n) * (2 ** d)

    return volume_est


def main():
    #Ex1
    dots = [1000, 10000, 100000]
    for n in dots:
        approximate_pi(n)
    #Ex2
    n = 100000
    d = 2
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    n = 100000
    d = 11
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    #Ex3
    n = 100000
    d = 11
    start = pc()
    for y in range (10):
        sphere_volume(n,d)
    stop = pc()
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")

    #Ex4
    n = 1000000
    d = 11
    start = pc()
    sphere_volume(n,d)
    stop = pc()
    print(f"Ex4: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")

    
    

if __name__ == '__main__':
	main()
