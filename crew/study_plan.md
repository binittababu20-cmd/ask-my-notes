## 3‑Day Study Plan for **20MCA203 – Design & Analysis of Algorithms (DAA)**  

| **Day** | **Focus** | **Activities** | **Time Allocation** |
|---------|-----------|----------------|---------------------|
| **Day 1** | **Module I – Foundations** (Algorithm analysis, asymptotic notations, recurrences, divide‑and‑conquer) | 1. **Quick‑read lecture notes / textbook** – 30 min  <br>2. **Create a one‑page cheat‑sheet** of Big‑O, Ω, Θ, little‑o, little‑ω with examples. <br>3. **Solve all Part A (3‑mark) questions** from the question‑bank that belong to Module I (identify them by their tags, e.g., D22 Q2 (3)). <br>4. **Work through 2–3 Part B (6‑mark) problems** that require solving a recurrence (Master theorem, recursion‑tree) and designing a divide‑and‑conquer algorithm. <br>5. **Review solutions** – note any steps you missed; add them to the cheat‑sheet. | 2 h total (breaks as needed) |
| **Day 2** | **Modules II & III – Greedy, DP, Backtracking & Branch‑and‑Bound** | 1. **Watch a short video** (10‑15 min) on greedy‑choice property and DP optimal‑substructure. <br>2. **Summarise key patterns** (e.g., activity‑selection, Huffman coding, knapsack) on a separate sheet. <br>3. **Practice Part A questions** from Modules II & III (≈8 questions total). <br>4. **Pick one greedy and one DP Part B problem** (6‑mark each) and write full solutions with justification of optimality. <br>5. **Backtracking/Branch‑and‑Bound** – solve a classic N‑Queens or traveling‑salesman bound problem (Part B). <br>6. **Self‑check** – compare with model answers; flag any concept gaps for quick review. | 2.5 h |
| **Day 3** | **Modules IV & V – Complexity, NP‑Completeness, Approximation & Randomized Algorithms** | 1. **Read summary tables** of P, NP, NP‑complete, NP‑hard; memorize the classic reductions (SAT → 3‑SAT → CLIQUE, etc.). <br>2. **Create flash‑cards** for each reduction and for common approximation ratios (e.g., 2‑approx for vertex‑cover). <br>3. **Do all remaining Part A questions** from Modules IV & V (≈8 questions). <br>4. **Solve two Part B problems**: <br> – One NP‑completeness proof (show a problem is NP‑complete). <br> – One approximation/randomized algorithm design (e.g., randomized quick‑sort expected time, or a 2‑approx algorithm for set‑cover). <br>5. **Full‑paper mock**: Randomly pick 5 Part A + 2 Part B questions from any modules, time yourself (30 min) to simulate exam pressure. <br>6. **Final review** – go over cheat‑sheet, flash‑cards, and any flagged mistakes. | 3 h (including mock) |

> **Tips for all three days**  
> - Keep a **“question‑tag” log** (e.g., D23 Q12 (6)) so you can see which papers repeat a topic.  
> - After each solution, write a **one‑sentence “why this works”** note; it helps with Part B justification marks.  
> - Use the **module‑wise question bank** to balance your practice: aim for at least 2‑3 Part B questions per module before the exam.  

---

## Quick 5‑Question Quiz (with Answers)

| # | Question (mix of modules) | Marks |
|---|---------------------------|-------|
| **1** | **(Module I)** State the Master Theorem and use it to find the asymptotic running time of the recurrence \(T(n)=4T(n/2)+n\). | 3 |
| **2** | **(Module II)** Explain why the greedy algorithm for the **activity‑selection** problem yields an optimal solution. | 3 |
| **3** | **(Module III)** Write the recurrence relation for the **0/1 knapsack** problem solved by dynamic programming and give its time‑complexity. | 3 |
| **4** | **(Module IV)** Prove that **VERTEX‑COVER** is NP‑complete by reducing **3‑SAT** to it (outline the reduction steps). | 6 |
| **5** | **(Module V)** Describe a **2‑approximation algorithm** for the **minimum vertex cover** problem and argue why its solution is at most twice the optimal size. | 6 |

### Answers

1. **Master Theorem (simplified)**  
   For \(T(n)=a\,T(n/b)+f(n)\) with \(a\ge1,\;b>1\):  
   - If \(f(n)=O(n^{\log_b a-\epsilon})\) for some \(\epsilon>0\) → \(T(n)=\Theta(n^{\log_b a})\).  
   - If \(f(n)=\Theta(n^{\log_b a}\log^k n)\) → \(T(n)=\Theta(n^{\log_b a}\log^{k+1} n)\).  
   - If \(f(n)=\Omega(n^{\log_b a+\epsilon})\) and regularity condition holds → \(T(n)=\Theta(f(n))\).  

   For \(T(n)=4T(n/2)+n\): \(a=4,\;b=2,\;\log_b a = \log_2 4 = 2\).  
   Here \(f(n)=n = O(n^{2-\epsilon})\) with \(\epsilon=1\).  
   → **Case 1** applies → \(T(n)=\Theta(n^{2})\).

2. **Greedy proof for activity‑selection**  
   - Sort activities by finishing time.  
   - Pick the first activity (earliest finish).  
   - Remove all activities that overlap it and repeat.  
   **Optimality argument:** By an exchange argument, any optimal schedule can be transformed to one that also picks the earliest‑finishing activity without reducing the number of selected activities. Repeating the argument yields a schedule identical to the greedy one, so the greedy solution is optimal.

3. **0/1 knapsack DP recurrence**  
   Let \(dp[i][w]\) be the maximum value achievable using the first \(i\) items with total weight ≤ \(w\).  
   Recurrence:  

   \[
   dp[i][w]=
   \begin{cases}
   dp[i-1][w] & \text{if } w_i > w \\
   \max\big(dp[i-1][w],\; dp[i-1][w-w_i] + v_i\big) & \text{otherwise}
   \end{cases}
   \]

   where \(w_i, v_i\) are weight and value of item \(i\).  

   **Time‑complexity:** \(O(nW)\) where \(n\) = number of items, \(W\) = knapsack capacity.

4. **NP‑completeness of VERTEX‑COVER (outline)**  
   - **Vertex‑Cover ∈ NP:** given a set of vertices, we can verify in polynomial time that every edge is incident to at least one chosen vertex.  
   - **Reduction from 3‑SAT:**  
     1. For each clause \(C_j = (ℓ_{j1} ∨ ℓ_{j2} ∨ ℓ_{j3})\) create a triangle of three vertices \(c_{j1},c_{j2},c_{j3}\) (one per literal).  
     2. For each variable \(x_i\) create two vertices \(x_i\) and \(\neg x_i\) and connect them with an edge (forcing a choice).  
     3. Connect each clause‑vertex \(c_{jk}\) to the variable‑vertex that corresponds to its literal.  
   - Set \(k = n + 2m\) where \(n\) = #variables, \(m\) = #clauses.  
   - **Correctness:**  
     *If the formula is satisfiable*, choose for each variable the vertex representing the true literal, and from each clause‑triangle pick the two vertices not representing the satisfied literal; total vertices = \(k\) and all edges are covered.  
     *Conversely*, any vertex cover of size ≤ \(k\) must pick exactly one of each variable pair and exactly two vertices from each clause triangle, which yields a truth assignment satisfying all clauses.  
   - Hence 3‑SAT ≤p VERTEX‑COVER, so VERTEX‑COVER is NP‑complete.

5. **2‑approximation for Minimum Vertex Cover**  
   - **Algorithm (simple greedy matching):**  
     1. Find any maximal matching \(M\) in the graph (i.e., a set of edges with no shared endpoints).  
     2. Return the set \(C\) consisting of **both endpoints** of every edge in \(M\).  
   - **Proof of 2‑approximation:**  
     *Lower bound:* Any vertex cover must contain at least one endpoint of each edge in a matching, so \(|C^*| \ge |M|\) where \(C^*\) is an optimal cover.  
     *Algorithm output size:* \(|C| = 2|M|\).  
     Therefore \(|C| = 2|M| \le 2|C^*|\).  
   - Hence the algorithm produces a vertex cover whose size is at most twice the optimal size.  

---  

**Good luck with your revision!** Use the plan to hit each module systematically, and the quiz to test recall before the exam. 🎓