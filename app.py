from flask import Flask, render_template, request, jsonify
import numpy as np

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/solve", methods=["POST"])
def solve():
    """Run Value Iteration on the grid and return value matrix + policy matrix."""
    data = request.get_json()
    n = data["n"]
    start = tuple(data["start"])  # (row, col)
    end = tuple(data["end"])      # (row, col)
    obstacles = [tuple(o) for o in data["obstacles"]]

    gamma = 0.9
    threshold = 1e-4
    max_iterations = 1000

    # Actions: up, down, left, right
    actions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    action_symbols = ["↑", "↓", "←", "→"]

    # Initialize value matrix
    V = np.zeros((n, n))

    # Obstacle cells and terminal cell
    obstacle_set = set(obstacles)

    for iteration in range(max_iterations):
        V_new = np.copy(V)
        delta = 0

        for r in range(n):
            for c in range(n):
                # Skip terminal state (end) and obstacles
                if (r, c) == end:
                    V_new[r][c] = 0
                    continue
                if (r, c) in obstacle_set:
                    V_new[r][c] = 0
                    continue

                max_val = float("-inf")
                for dr, dc in actions:
                    nr, nc = r + dr, c + dc
                    # If out of bounds or obstacle, stay in place
                    if nr < 0 or nr >= n or nc < 0 or nc >= n or (nr, nc) in obstacle_set:
                        nr, nc = r, c
                    reward = -1
                    val = reward + gamma * V[nr][nc]
                    if val > max_val:
                        max_val = val

                V_new[r][c] = max_val
                delta = max(delta, abs(V_new[r][c] - V[r][c]))

        V = V_new
        if delta < threshold:
            break

    # Extract policy
    policy = [["" for _ in range(n)] for _ in range(n)]
    for r in range(n):
        for c in range(n):
            if (r, c) == end:
                policy[r][c] = "★"
                continue
            if (r, c) in obstacle_set:
                policy[r][c] = "■"
                continue

            best_action = 0
            max_val = float("-inf")
            for i, (dr, dc) in enumerate(actions):
                nr, nc = r + dr, c + dc
                if nr < 0 or nr >= n or nc < 0 or nc >= n or (nr, nc) in obstacle_set:
                    nr, nc = r, c
                reward = -1
                val = reward + gamma * V[nr][nc]
                if val > max_val:
                    max_val = val
                    best_action = i

            policy[r][c] = action_symbols[best_action]

    # Round values for display
    value_matrix = [[round(float(V[r][c]), 2) for c in range(n)] for r in range(n)]

    return jsonify({
        "value_matrix": value_matrix,
        "policy_matrix": policy
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
