from datetime import datetime
import random
import math
import matplotlib.pyplot as plt
print(datetime.now())
print("24F-0518")



print(datetime.now())
print("24F-0518")

def f(x):
    return -(x - 3)**2 + 9

step = 0.1

# ── (a) Simple Hill Climbing ──────────────────────────────────────────────
print("\n(a) Simple Hill Climbing")
current = 0.0
simple_path = [current]
while True:
    if f(current + step) > f(current):
        current = round(current + step, 10)
    elif f(current - step) > f(current):
        current = round(current - step, 10)
    else:
        break
    simple_path.append(current)
print("Path:", [round(x, 2) for x in simple_path])
print(f"Best x: {round(current, 4)}, f(x): {round(f(current), 4)}")

# ── (b) Steepest-Ascent Hill Climbing ────────────────────────────────────
def CSP():
    """Required placeholder function (random implementation)."""
    return random.randint(1, 100)

print("\n(b) Steepest-Ascent Hill Climbing")
current = 0.0
steep_path = [current]
while True:
    neighbors = [current + step, current - step]
    best = max(neighbors, key=f)
    if f(best) > f(current):
        current = round(best, 10)
        steep_path.append(current)
    else:
        break
print("Path:", [round(x, 2) for x in steep_path])
print(f"Best x: {round(current, 4)}, f(x): {round(f(current), 4)}")

# ── (c) Random-Restart Hill Climbing ─────────────────────────────────────
print("\n(c) Random-Restart Hill Climbing")

def steepest_ascent(start):
    cur = start
    path = [cur]
    while True:
        neighbors = [cur + step, cur - step]
        best = max(neighbors, key=f)
        if f(best) > f(cur):
            cur = round(best, 10)
            path.append(cur)
        else:
            break
    return cur, f(cur), path

all_paths = []
best_x, best_val, best_start = None, -1e9, None
for _ in range(10):
    start = random.uniform(-10, 10)
    x, val, path = steepest_ascent(start)
    all_paths.append((start, path))
    if val > best_val:
        best_x, best_val, best_start = x, val, start

print(f"Best starting point : {round(best_start, 4)}")
print(f"Best x found        : {round(best_x, 4)}")
print(f"Best f(x)           : {round(best_val, 4)}")

# ── (d) Plot trajectories ─────────────────────────────────────────────────
xs = [v / 10 for v in range(-100, 101)]
ys = [f(v) for v in xs]

plt.figure(figsize=(10, 5))
plt.plot(xs, ys, 'k-', linewidth=2, label='f(x)')
for i, (start, path) in enumerate(all_paths):
    fvals = [f(x) for x in path]
    plt.plot(path, fvals, marker='o', markersize=4,
             label=f'Restart {i+1} (x0={round(start,2)})')
plt.title("Random-Restart Hill Climbing Trajectories")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend(fontsize=7, loc='lower right')
plt.tight_layout()
plt.show()