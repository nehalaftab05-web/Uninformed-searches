# 🤖 AI Search Algorithms — Grid Pathfinding

**Course:** CS2002 — Artificial Intelligence  
**Section:** BCS-4E | Spring 2026  
**Institution:** FAST School of Computing, Chiniot-Faisalabad  
**Submitted By:** Roll No. 24f-0522 & 24f-0518  
**Submission Date:** 17 February 2026  

---

## 📌 Project Overview

This project implements and compares **6 classical uninformed search algorithms** on a dynamic grid environment with static walls and moving obstacles:

| Algorithm | Complete | Optimal | Memory |
|-----------|----------|---------|--------|
| BFS | ✅ | ✅ (unweighted) | High |
| DFS | ❌ | ❌ | Low |
| UCS | ✅ | ✅ | High |
| DLS | ❌ (limit dependent) | ❌ | Low |
| IDDFS | ✅ | ✅ (unweighted) | Low |
| Bidirectional Search | ✅ | ✅ | Medium |

---

## 🚀 How to Run

1. Clone the repository:
```bash
git clone https://github.com/YourUsername/AI-Search-Algorithms.git
cd AI-Search-Algorithms
```

2. Install dependencies (if any):
```bash
pip install -r requirements.txt
```

3. Run the main file:
```bash
python main.py
```

---

## 🔍 Algorithms Explained

### 1. Breadth First Search (BFS)
Explores level by level using a **Queue (FIFO)**. Guarantees shortest path in unweighted graphs.

### 2. Depth First Search (DFS)
Explores deep along one branch using a **Stack (LIFO)**. Memory efficient but not optimal.

### 3. Uniform Cost Search (UCS)
Expands the lowest cumulative cost node using a **Priority Queue**. Optimal for weighted graphs.

### 4. Depth Limited Search (DLS)
DFS with a maximum depth cap. Prevents infinite loops but may miss deep solutions.

### 5. Iterative Deepening DFS (IDDFS)
Runs DLS repeatedly with increasing depth. Best of both BFS and DFS.

### 6. Bidirectional Search
Searches simultaneously from start and goal. Reduces search space to O(b^(d/2)).

---

## 📊 Key Findings

- **BFS** → Best for unweighted grids, memory-heavy
- **DFS** → Fast and light, but no shortest path guarantee
- **UCS** → Essential when path costs vary
- **DLS** → Good for controlled depth, needs manual tuning
- **IDDFS** → Most balanced: complete, optimal, memory-efficient
- **Bidirectional** → Fastest in open symmetric environments

---

## 📝 Blog Post

Read the full explanation on Medium:  
🔗 [Navigating the Maze: A Practical Guide to Uninformed Search Algorithms](https://medium.com/@f240518/navigating-the-maze-a-practical-guide-to-uninformed-search-algorithms-a1ae73bae08e)

---

## 📚 References

- Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach*
- Standard graph search theory and algorithm analysis
