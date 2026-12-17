# FN6 · Inverse Functions (Section 1.7)

**Objective:** Find the inverse of a one-to-one function.

Answer key. Compare it with your own solutions only after solving.

---

## Problem 1  
`FN6-F-01` · CheckIt Practice · item type FN6.a

Swap: $x = \dfrac{-5y + 7}{3y - 2}$. Multiply by the denominator: $x(3y - 2) = -5y + 7$. Collect the $y$ terms: $3xy + 5y = 2x + 7$, so $y(3x + 5) = 2x + 7$. Divide: $f^{-1}(x) = \dfrac{2x + 7}{3x + 5}$. (Forms with the top and bottom both multiplied by $-1$ are also correct.) Here $x \ne - \frac{5}{3}$, since $f$ never outputs $- \frac{5}{3}$.

---

## Problem 2  
`FN6-F-02` · CheckIt Practice · item type FN6.a

Swap: $x = \dfrac{y + 2}{-7y + 5}$. Multiply by the denominator: $x(-7y + 5) = y + 2$. Collect the $y$ terms: $-7xy - y = -5x + 2$, so $y(-7x - 1) = -5x + 2$. Divide: $g^{-1}(x) = \dfrac{-5x + 2}{-7x - 1} = \dfrac{5x - 2}{7x + 1}$. (Forms with the top and bottom both multiplied by $-1$ are also correct.) Here $x \ne - \frac{1}{7}$, since $g$ never outputs $- \frac{1}{7}$.

---

## Problem 3  
`FN6-F-03` · CheckIt Practice · item type FN6.e

The rule says: subtract $1$, raise to the fifth power, then subtract $7$. Undo in reverse order: add $7$, take the fifth root, then add $1$: $g^{-1}(x) = \sqrt[5]{x + 7} + 1$, also written $(x + 7)^{1/5} + 1$.

---

## Problem 4  
`FN6-F-04` · CheckIt Practice · item type FN6.e

The rule says: add $2$, take the cube root, then add $1$. Undo in reverse order: subtract $1$, raise to the third power, then subtract $2$: $g^{-1}(x) = (x - 1)^3 - 2$.

---

## Problem 5  
`FN6-A-01` · Putting It Together Practice · item type FN6.a, FN6.b

a) Swap: $x = \dfrac{3y + 2}{5y + 7}$. Multiply by the denominator: $x(5y + 7) = 3y + 2$. Collect the $y$ terms: $5xy - 3y = -7x + 2$, so $y(5x - 3) = -7x + 2$. Divide: $f^{-1}(x) = \dfrac{-7x + 2}{5x - 3}$. (Forms with the top and bottom both multiplied by $-1$ are also correct.)

b) Substitute $\dfrac{-7x + 2}{5x - 3}$ into $f$; multiplying the top and bottom by $5x - 3$ clears the small fractions, and every term without $x$ cancels, leaving $\dfrac{-11x}{-11} = x$ for $x \\ne \frac{3}{5}$ (the domain of $f^{-1}$, the function applied first).

c) Substitute $\dfrac{3x + 2}{5x + 7}$ into $f^{-1}$ and multiply the top and bottom by $5x + 7$: the result simplifies to $\dfrac{-11x}{-11} = x$ for $x \\ne - \frac{7}{5}$ (the domain of $f$, the function applied first).

d) Domain of $f$: $(-\infty, - \frac{7}{5}) \cup (- \frac{7}{5}, \infty)$. Domain of $f^{-1}$: $(-\infty, \frac{3}{5}) \cup (\frac{3}{5}, \infty)$. They trade places: the domain of $f$ is the range of $f^{-1}$, and the domain of $f^{-1}$ is the range of $f$.

---

## Problem 6  
`FN6-A-02` · Putting It Together Practice · item type FN6.b

a) $f(g(x)) = 2\left(\sqrt[3]{\dfrac{x + 7}{2}}\right)^3 - 7 = (x + 7) - 7 = x$. $g(f(x)) = \sqrt[3]{\dfrac{(2x^3 - 7) + 7}{2}} = \sqrt[3]{x^3} = x$.

b) $q(16) = \sqrt[3]{8} + 7 = 9$ and $f(9) = 1451$, not $16$. So $q$ is not the inverse: $f(q(16))$ would have to return $16$.

c) $f$ cubes, multiplies by $2$, then subtracts $7$. The inverse must undo the last step first (add $7$), then divide by $2$, then take the cube root. $q$ undoes the steps in the wrong order.

---

## Problem 7  
`FN6-A-03` · Putting It Together Practice · item type FN6.c

a) Yes. $f$ rises from left to right on its whole domain, so every horizontal line intersects its graph at most once.

b) No. The horizontal line $y = 1$ intersects the graph of $g$ at $x = -3$, $x = 1$, $x = 4$: $g(-3) = 1$, $g(1) = 1$, $g(4) = 1$.

c) $-2$, because $f(-2) = -2$: at height $-2$, read across to the graph, then straight to the $x$-axis to read $x = -2$.

d) Any interval where $g$ only rises or only falls, for example $[-2, 2]$, where it falls from $4$ to $0$: each horizontal line then intersects it at most once. (Also accepted: $[-4, -2]$ or $[2, 4]$.)

---

## Problem 8  
`FN6-A-04` · Putting It Together Practice · item type FN6.d

a) Without the restriction, the quadratic $(x - 2)^2 - 1$ gives $0$ at both $x = 1$ and $x = 3$: the parabola is symmetric about $x = 2$.

b) Swap: $x = (y - 2)^2 - 1$, so $(y - 2)^2 = x + 1$. Because $y \ge 2$, $y - 2 \ge 0$, so take the nonnegative square root: $g^{-1}(x) = \sqrt{x + 1} + 2$.

c) Domain $[-1, \infty)$ (the range of $g$); range $[2, \infty)$ (the restricted domain of $g$).

d) $g(5) = 8$ and $g^{-1}(8) = \sqrt{9} + 2 = 5$.

---

## Problem 9  
`FN6-A-05` · Putting It Together Practice · item type FN6.f

a) $1$: find $-1$ in the output column of $f$ and read its input.

b) $-1$ and $0$: an inverse undoes $f$, so each composition returns its starting value.

c) Swap the columns: $f^{-1}(-2) = 3$, $f^{-1}(-1) = 1$, $f^{-1}(0) = 2$, $f^{-1}(2) = 0$, $f^{-1}(3) = 4$. Domain $\{-2, -1, 0, 2, 3\}$; range $\{0, 1, 2, 3, 4\}$.

d) No. $g(1) = g(2) = 5$, so a reversed table would give the input $5$ two outputs.

---

## Problem 10  
`FN6-A-06` · Putting It Together Practice · item type FN6.g

a) $F(8) = 3 + 1.75(8) = 17$: an 8-mile ride costs $\$17$.

b) Solve $d = 3 + 1.75m$ for $m$: $F^{-1}(d) = \dfrac{d - 3}{1.75}$ miles, for $d \ge 3$ (the minimum fare).

c) $\dfrac{20.5 - 3}{1.75} = 10$: with $\$20.50$ you can ride $10$ miles.

d) $F(8) = 17$ and $F^{-1}(17) = 8$: $F$ turns 8 miles into dollars, and $F^{-1}$ turns those dollars back into 8 miles.

---

## Problem 11  
`FN6-S-01` · Spot the Slip · item type FN6.a

a) $f^{-1}$ means the inverse function, not the reciprocal $1/f(x)$; the $-1$ is not an exponent.

b) No: it gives $4$. An inverse must return $0$.

c) Swap: $x = \dfrac{2y - 1}{5y - 3}$. Multiply by the denominator: $x(5y - 3) = 2y - 1$. Collect the $y$ terms: $5xy - 2y = 3x - 1$, so $y(5x - 2) = 3x - 1$. Divide: $f^{-1}(x) = \dfrac{3x - 1}{5x - 2}$. (Forms with the top and bottom both multiplied by $-1$ are also correct.) Here $x \ne \frac{2}{5}$, since $f$ never outputs $\frac{2}{5}$.

---

## Problem 12  
`FN6-B-01` · Looking Ahead to Calculus · item type FN6.g

*Calculus idea:* Derivative of an inverse: slopes at mirrored points across \(y = x\) are reciprocals.

a) $f^{-1}(x) = \dfrac{x + 5}{2}$. Slopes $2$ and $\dfrac{1}{2}$: reciprocals. Swapping $x$ and $y$ swaps rise and run.

b) $(8, 2)$: since $g(2) = 8$, $g^{-1}(8) = 2$. The graphs are mirror images across $y = x$.

c) $\dfrac{1}{12}$. Reflecting across $y = x$ swaps rise and run, so when the original tangent has a finite, nonzero slope, the tangent at the mirrored point has the reciprocal slope. In calculus this is the derivative of an inverse: $(g^{-1})^\prime(8) = \dfrac{1}{g^\prime(2)}$.
