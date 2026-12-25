"""Gradient descent on f(x, y) = (x - 3)^2 + 2(y + 1)^2, minimum at (3, -1)."""
x, y, lr = 0.0, 0.0, 0.1
for step in range(41):
    if step in (0, 1, 2, 5, 10, 20, 40):
        print(f"step {step:2d}: x = {x:7.4f}, y = {y:7.4f}, f = {(x - 3) ** 2 + 2 * (y + 1) ** 2:9.6f}")
    gx, gy = 2 * (x - 3), 4 * (y + 1)
    x, y = x - lr * gx, y - lr * gy
for lr in (0.4, 0.55):
    x = y = 0.0
    for _ in range(20):
        x, y = x - lr * 2 * (x - 3), y - lr * 4 * (y + 1)
    print(f"learning rate {lr}: after 20 steps x = {x:.4f}, y = {y:.4g}")
