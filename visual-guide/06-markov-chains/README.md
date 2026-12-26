[All topics](../README.md) · [Previous](../05-martingales/README.md) · [Next](../07-brownian-motion/README.md)

# 06 · Markov chains and renewal

**How fast does a chain forget its starting state?**

*What you need* — Conditional probability from 04 and matrix products from 02.

![The working probabilities from opposite starting states converge to two thirds as their gap shrinks by a factor of four each day.](mixing.svg)

### Condition on the current state

A working machine remains working with probability $3/4$. A down machine returns to work with probability $1/2$. For the working probability $u_n$, condition on today's state.

$$
u_{n+1}=\tfrac34u_n+\tfrac12(1-u_n)=\tfrac12+\tfrac14u_n.
$$

A fixed point satisfies $u=1/2+u/4$, giving $u=2/3$. Subtract that equation at each step to get $u_n-2/3=(u_0-2/3)4^{-n}$. This proves convergence here. A stationary distribution alone would not prove convergence for every chain.

At $u_0=1$ the two successful paths weigh $9/16$ and $1/8$, giving $u_2=11/16$. With states ordered W, D, the transition matrix is

$$
P=\begin{pmatrix}3/4&1/4\\1/2&1/2\end{pmatrix}.
$$

The same answer is the first entry of $(1,0)P^2$. Each row gives the distribution from one starting state.

### When a state traps the chain

Consider a walk on $0,1,2,3$. It stays at zero, moves left or right with equal chance from 1 or 2, and returns to 2 from 3. Now row zero is $(1,0,0,0)$ and row three is $(0,0,1,0)$. Starting from state two, the only route to zero in exactly two steps is $2\to1\to0$, with probability $1/4$.

### When you observe between arrivals

![Two of four intervals are long. On the timeline those long intervals occupy six out of eight time units.](inspection.svg)

An observer samples one instant on the timeline. If $A_t$ is the time since the preceding arrival and $B_t$ is the time to the next arrival, the elapsed time $A_t$ plus the remaining time $B_t$ equals the enclosing interval. If intervals of lengths one and three alternate, the long intervals occupy three quarters of the timeline, even though only half the intervals are long.

**Try it.** In the machine example, suppose the machine starts down. Find its chance of working after two days by both methods.

<details>
<summary>Compare paths and recurrence</summary>

The paths contribute $(1/2)(3/4)+(1/2)(1/2)=5/8$. The recurrence gives $u_1=1/2$ and $u_2=1/2+(1/4)(1/2)=5/8$. The difference from the working start is exactly $1/16$.

</details>

## Read alongside the figures

- [Gallager · Finite-state Markov chains, PDF pp. 3–6](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/3558b08622765d26c2b0a7d2eeeac885_MIT6_262S11_chap03.pdf#page=3) · Find the closed classes in Figure 3.1 and compare the periodic examples.
- [Gallager · Poisson processes, PDF p. 2](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/3a19ce0e02d0008877351bfa24f3716a_MIT6_262S11_chap02.pdf#page=2) · Read the event times and the count in Figure 2.1.
- [Gallager · Renewal processes, PDF p. 13](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/931ffa0940899c27f34b71ad64fd2bb0_MIT6_262S11_chap04.pdf#page=13) · Follow the triangular areas under the residual-wait graph.
- [Gallager · Continuous-time Markov processes, PDF p. 5](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/39a87732501aeba518cb3cc47e7e3541_MIT6_262S11_chap06.pdf#page=5) · Use the queue diagram to distinguish rates from transition probabilities.
- [Setosa, Markov chains explained visually](https://setosa.io/ev/markov-chains/index.html) · Adjust the arrows of a chain and compare its long-run behavior with the two-state example.

[Figure source](../source/06.tex) · [Figure credits](../CREDITS.md) · [All topics](../README.md) · [Previous](../05-martingales/README.md) · [Next](../07-brownian-motion/README.md)
