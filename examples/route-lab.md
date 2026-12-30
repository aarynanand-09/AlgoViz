# One ride or five minutes?

**A five-minute graph lab** · [Run the Python version](routes.ipynb) · [AlgoViz](../README.md)

You are going from **A** to **D**. Every arrow is a one-way bus ride. The number on it is the travel time in minutes. Transfers take no extra time.

```mermaid
flowchart LR
    A((A)) -->|9| D((D))
    A -->|2| B((B))
    B -->|3| D
    A -->|1| C((C))
    C -->|6| D
```

| Depart | Arrive | Minutes |
|---|---|---:|
| A | D | 9 |
| A | B | 2 |
| B | D | 3 |
| A | C | 1 |
| C | D | 6 |

## 1 · Predict before opening the answers

Which route uses the fewest rides? Which gets you there fastest?

<details>
<summary>Compare the three routes</summary>

| Route | Rides | Minutes |
|---|---:|---:|
| A → D | **1** | 9 |
| A → B → D | 2 | **5** |
| A → C → D | 2 | 7 |

Breadth-first search (BFS) groups stops by the number of rides from A. D is one ride away. Dijkstra’s algorithm minimizes total time when every edge weight is nonnegative.

</details>

## 2 · Catch a tempting mistake

A program stops the moment it first assigns D a time. It reads A’s outgoing edges in table order. What answer does it return? At what point is it safe to stop?

<details>
<summary>Trace the priority queue</summary>

| Stop finalized | Best time to B | Best time to C | Best time to D | Best route to D so far |
|---|---:|---:|---:|---|
| A | 2 | 1 | 9 | A → D |
| C | 2 | 1 | 7 | A → C → D |
| B | 2 | 1 | 5 | A → B → D |
| D | 2 | 1 | 5 | A → B → D |

Stopping on discovery returns 9. The first estimate is only an upper bound. Stop when D is removed as the unsettled node with the smallest current distance. All remaining routes through unsettled stops cost at least that much, since no ride can subtract time.

</details>

## 3 · Change one edge

Replace the direct ride's cost of 9 with **x ≥ 0**. For which values of x is the direct ride the unique fastest route? When does it tie? Does the BFS answer change?

<details>
<summary>Check the boundary case</summary>

The fastest time is **min(x, 5)**. The direct ride wins outright below 5, ties at 5 and loses above 5. BFS always chooses the direct ride because it still uses one edge. With strict improvement as the update rule, the direct route remains the stored path at the tie.

</details>

## 4 · Reverse the journey

Can you get back from D to A? What if every bus runs in both directions?

<details>
<summary>Check reachability</summary>

D has no outgoing edge, so the original return trip is impossible. With two-way service, D → B → A takes 5 minutes. A renderer that draws arrows while the algorithm silently traverses both ways would give a misleading answer.

</details>

## Reuse this exercise

Ask pairs to defend different objectives, then have them identify the first moment at which the two algorithms disagree. The [notebook](routes.ipynb) uses a simpler three-stop network. The [regression test](../tests/test_route_lab.py) checks this four-stop extension against the actual implementation.

For feedback, [report a confusing step](https://github.com/aarynanand-09/AlgoViz/issues/new) with the question number, your prediction and what you expected to see. Please leave out student names and grades.
