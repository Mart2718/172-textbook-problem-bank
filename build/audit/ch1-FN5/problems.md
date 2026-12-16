# FN5 · Operations and Composition (Section 1.6)

**Objective:** Find the sum, difference, product, quotient, and composition of two or more functions and evaluate them.

Solve every problem. Graphs are in `figures/`, named by problem number.

---

## Problem 1

Let $r(x) = 3x^2 - 3x$ and $f(x) = 5x + 3$. Find the following.

a. $r(x) + f(x)$

b. $r(x) - f(x)$

c. $r(x) \cdot f(x)$

d. $\dfrac{r(x)}{f(x)}$

---

## Problem 2

Let $r(x) = \sqrt{4x + 1}$ and $f(x) = \dfrac{4x}{x + 3}$. Find the following.

a. $r(x) + f(x)$

b. $r(x) - f(x)$

c. $r(x) \cdot f(x)$

d. $\dfrac{r(x)}{f(x)}$

---

## Problem 3

Let $r(x) = 4x + 5$ and $f(x) = 3x^2 - 2x$. Find the following.

a. $f(r(x))$

b. $r(f(-3))$

---

## Problem 4

Let $p(x) = 3x^2 + 2$ and $f(x) = \sqrt{3x + 3}$. Find the following.

a. $f(p(x))$

b. $p(f(4))$

---

## Problem 5

Let $g(x) = 3x - 5$ and $f(x) = 2x^2 - 3$.

a. $(g + f)(x)$

b. $(g \cdot f)(x)$, expanded

c. $(g \circ f)(x)$, simplified

d. $(f \circ g)(x)$, simplified. Is it the same as part (c)?

e. Use part (c) to find $(g \circ f)(-1)$, then check it from the inside out.

---

## Problem 6

The tables give every value of $f$ and $g$. If something is undefined, explain why.

*Values of $f(x)$*

| $x$ | $f(x)$ |
|---|---|
| $0$ | $4$ |
| $1$ | $4$ |
| $2$ | $5$ |
| $3$ | $1$ |
| $4$ | $5$ |
| $5$ | $6$ |



*Values of $g(x)$*

| $x$ | $g(x)$ |
|---|---|
| $0$ | $3$ |
| $1$ | $2$ |
| $2$ | $3$ |
| $3$ | $7$ |
| $4$ | $4$ |
| $5$ | $1$ |

a. $(f \circ g)(5)$

b. $f(f(2))$

c. $g(f(5))$

d. Find every $x$ with $f(g(x)) = 1$.

e. What are the domain and range of $f \circ g$? List each as a set.

---

## Problem 7

The functions $p$ and $q$ are graphed below. If something is undefined, explain why.

**Graph for Problem 7**

![Graph for Problem 7](figures/problem-07a.png)

*Alt text (what a screen-reader student hears):* Graph of p: connected line segments joining the points (-4, 2), (-2, -2), (0, 1), (2, 3), (4, 4), with closed dots at both ends. The domain is [-4, 4]. Grid lines are 1 unit apart; the x-axis is shown from -5 to 5 and the y-axis from -3 to 5. A table of values for this graph is available below it.

*Table of values (collapsed toggle on the page):*

| $x$ | $p(x)$ |
|---|---|
| -4 | 2 |
| -3.5 | 1 |
| -3 | 0 |
| -2.5 | -1 |
| -2 | -2 |
| -1.5 | -1.25 |
| -1 | -0.5 |
| -0.5 | 0.25 |
| 0 | 1 |
| 0.5 | 1.5 |
| 1 | 2 |
| 1.5 | 2.5 |
| 2 | 3 |
| 2.5 | 3.25 |
| 3 | 3.5 |
| 3.5 | 3.75 |
| 4 | 4 |

**Graph for Problem 7**

![Graph for Problem 7](figures/problem-07b.png)

*Alt text (what a screen-reader student hears):* Graph of q: connected line segments joining the points (-3, -2), (-1, 2), (1, 2), (3, 0), with closed dots at both ends. The domain is [-3, 3]. Grid lines are 1 unit apart; the x-axis is shown from -4 to 4 and the y-axis from -3 to 3. A table of values for this graph is available below it.

*Table of values (collapsed toggle on the page):*

| $x$ | $q(x)$ |
|---|---|
| -3 | -2 |
| -2.5 | -1 |
| -2 | 0 |
| -1.5 | 1 |
| -1 | 2 |
| -0.5 | 2 |
| 0 | 2 |
| 0.5 | 2 |
| 1 | 2 |
| 1.5 | 1.5 |
| 2 | 1 |
| 2.5 | 0.5 |
| 3 | 0 |

a. $(p \circ q)(-3)$

b. $q(p(1))$

c. $p(p(0))$

d. $(q \circ p)(4)$

e. Find every $x$ with $q(p(x)) = 0$.

---

## Problem 8

Let $f(x) = \sqrt{x + 5}$ and $g(x) = x^2 - 9$.

a. Write $(f \cdot g)(x)$ and $\left(\dfrac{f}{g}\right)(x)$.

b. Find $\left(\dfrac{f}{g}\right)(-1)$.

c. Is $\left(\dfrac{f}{g}\right)(3)$ defined? Is $\left(\dfrac{f}{g}\right)(-6)$? Explain each.

d. What is the domain of $\dfrac{f}{g}$? Use interval notation.

---

## Problem 9

A store has a $\$75$-off coupon and a $20\%$-off sale, and you may use both, in either order. Let $p$ be the original price in dollars. The original price is at least $\$100$. Each discount applies to the current price, including the price after the other discount.

a. Write $D(p)$, the price after the $\$75$ coupon, and $S(p)$, the price after the $20\%$ sale.

b. Write $S(D(p))$ and $D(S(p))$. Which order does each one describe?

c. The bike costs $\$850$. Find the final price both ways.

d. Which order saves more, and by how much? Does that amount depend on the price? Use your formulas.

---

## Problem 10

Let $f(x) = \sqrt{x - 4}$ and $g(x) = x^2 - 5$.

a. Find $(f \circ g)(5)$.

b. Is $(f \circ g)(0)$ defined? Explain.

c. Find $(f \circ g)(x)$ and its domain.

d. Find $(g \circ f)(x)$ and simplify it. What is its domain? Explain.

---

## Problem 11

Let $g(x) = x^2 - 2$ and $f(x) = 2x + 5$. A student was asked to find $f(g(x))$.

> *A student's work:*
> $f(g(x)) = \left(2x + 5\right)^2 - 2$
> $= 4 x^{2} + 20 x + 23$
>

a. Find the slip in the student's work and explain it in a sentence.

b. Find $f(g(x))$ correctly.

---

## Problem 12

A weather balloon is at altitude $A(t) = 300 + 270t$ meters, $t$ minutes after launch. The air temperature at altitude $A$ meters is about $T(A) = 22 - 0.006A$ °C.

a. Write $T(A(t))$ and simplify. What does it measure?

b. What is the slope of $T(A(t))$? Give its units, and show how it comes from the slopes of $T$ and $A$.

c. Calculus extends this to curves. If the balloon's altitude were not linear, how might you find how fast the temperature changes at one moment?
