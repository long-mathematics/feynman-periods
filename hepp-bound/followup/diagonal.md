# A height-two example invisible to a family of divisibility tests

Can the trivalent forest identity alone force the diagonal of a graph polynomial to detect an arithmetic signal at 3? We give a negative answer for the precise test below. The example has a smooth elliptic cubic of height two in characteristic 3. Yet every index in the test gives at least one extra factor of 3. **This example is outside the graph class.** The question for the Martin sequences of primitive graphs remains open here.

## Setup and test

Take integer polynomials $f_0\ne0,f_1,f_2,f_3,f_{123}$ in variables $X$, satisfying $f_0 f_{123}=\sum_{i<j}f_i f_j$. Put

$$
\Psi=f_0\sum_{i<j}(s_i+f_i/f_0)(s_j+f_j/f_0),\qquad
D_n=[(s_1s_2s_3\prod_{x\in X}x)^n]\Psi^{2n}.
$$

The identity ensures polynomiality. For a graph with a trivalent vertex, the incident edge variables and forest polynomials have this form. See [Panzer and Yeats, proof of Lemma 6.16](https://arxiv.org/pdf/2304.05299v2#page=49). Their expansion, reindexed by triples of nonnegative integers with $\sum_i a_i=n$, gives

$$
[(s_1s_2s_3)^n]\Psi^{2n}=f_0^n\sum_a C_n(a)\prod_i f_i^{a_i},
\qquad
C_n(a)=\frac{(2n)!}{\prod_i(n-a_i)!}\prod_i\binom{n+a_i}{a_i}.
$$

Indeed the quadratic term missing index $i$ is chosen $n-a_i$ times, giving $n+a_i$ occurrences of the shifted variable with index $i$.

Write $v=v_3$, $v(0)=+\infty$, $m_t=\min_{\sum a_i=t}v(C_t(a))$. At any $n=k3^r-1$ with $r\ge1$, $k\ge1$ and $3\nmid k$, say that $n$ is a witness if

$$
v(D_n)\le 3r+m_{k-1}+v(2k-1).
$$

The proposed implication under test is that height two of the cubic in the model below forces some witness under the displayed forest identity. We make no assumption that these thresholds exhaust the information in $D_n$.

## Example

Let $X=(u,w,x,y,z)$. Set
$F=x^3-xz^2-y^2z$, $f_0=uw$, $(f_1,f_2,f_3)=(2,2,-1)F$ and $f_{123}=0$. The identity holds since $4-2-2=0$. We have

$$
\Psi=uw(s_1s_2+s_1s_3+s_2s_3)+F(s_1+s_2+4s_3).
$$

All three $f_0 f_i$ reduce to $-uwF$ modulo 3. The diagonal of $(uwF)^n$ is

$$
e_n=[(xyz)^n]F^n=
\begin{cases}
(-1)^{3j}(4j)!/(j!^2(2j)!) & n=4j,\\
0 & 4\nmid n .
\end{cases}
$$

The term counts must be $(j,j,2j)$. In particular $e_2=0$ and $e_8=420$ has valuation one. The cubic is smooth over $\mathbb F_3$ since the affine equation $y^2=x^3-x$ has nonzero $x$ derivative and the $z$ derivative is nonzero at infinity. For a generic point $P=(x,y)$, the tangent slope is $1/y$, giving $2P=(x+1/y^2,-y-1/y^3)$. The line through $P,2P$ has slope $y^3-1/y$. The chord formula and $x^3=x+y^2$ give $3P=(x^9,-y^9)$. Thus multiplication by 3 sends the local parameter $-x/y$ to minus its ninth power. This proves height two for the elliptic formal group.

Write $c=(2,2,-1)$. We get $D_n=e_n L_n$, with

$$
L_n=\sum_a C_n(a)\prod_i c_i^{a_i}
=\binom{2n}{n}\sum_{j=0}^n\binom nj^2 4^{n-j}\binom{2j}j.
$$

For the second expression select $n$ quadratic and $n$ linear factors in the $s_i$. In the linear factors choose $s_1+s_2$ exactly $j$ times. In the quadratic factors choose $s_3(s_1+s_2)$ exactly $j$ times. The remaining central coefficient of $(s_1+s_2)^{2j}$ gives the last binomial.

## The extra factor at every index

**Claim.** For every admissible $k,r$,

$$
v(L_{k3^r-1})\ge 3r+m_{k-1}+v(2k-1)+1.
$$

First, for any prime $p$ and any $n$, we have $(n+1)^2\mid C_n(a)$. In Legendre's formula consider a scale $P=p^j$ dividing $n+1$. Write $a_i=P A_i+u_i$, $0\le u_i<P$. Then $\sum u_i=P-1+\delta P$ with $\delta=0$ or $1$. The multinomial contributes $1-\delta$ at this scale and the binomials contribute the number $N$ of nonzero residues. If $\delta=0$, $N\ge1$. If $\delta=1$, $N=3$. Thus each such scale contributes at least two. All other scales contribute nonnegatively.

Now set $R=3^r$, $l=k-1$, $n=kR-1$. Let $s$ be maximal in $[0,r]$ such that at least two entries of $a$ are divisible by $3^s$. At each scale $3^j$ with $s<j\le r$ the count $N$ is at least two. The preceding calculation therefore gives at least $2r+(r-s)$ up to scale $R$.

At scale $R$ use the notation $A_i,u_i,\delta$ above, so $\sum A_i=l-\delta$. For the scales strictly above $R$, Legendre’s formula gives exactly the valuation of

$$
K=\frac{(2l+1)!}{\prod_i(l-A_i)!}
\prod_i\frac{(l+A_i+\mathbf 1_{u_i>0})!}{l!\,A_i!}.
$$

Indeed floor each factorial argument in $C_n$ after division by $R$ and take the valuation of the resulting quotient. If $\delta=0$, $K$ is an integer multiple of $(2l+1)C_l(A)$. If $\delta=1$, all $u_i$ are positive and all $l-A_i\ge1$. Choose $t$ minimizing $v(l-A_t)$. With $\mathbf e_t$ the unit vector,

$$
\frac{K}{(2l+1)C_l(A+\mathbf e_t)}
=\frac{(A_t+1)\prod_{i\ne t}(l+A_i+1)}{l-A_t}.
$$

The 3-part of $l-A_t$ divides every $l-A_i$, hence also their sum $2l+1$ and each difference $(2l+1)-(l-A_i)$. The ratio is 3-integral. In both cases the high scales give at least $v(2k-1)+m_l$.

Finally group the triples into orbits of cyclic rotation. All orbits have length three since $3\nmid n$. The coefficient $C_n$ and $s$ are constant on an orbit. If $s=0$, the three monomials in $c$ agree modulo 3, so their sum is divisible by 3. Otherwise two exponents are multiples of $3^s$ and the third is $-1$ modulo $3^s$. Each $c_i^{3^s}$ is $-1$ modulo $3^{s+1}$ by iterated cubing. Hence the three monomials are congruent, up to the common sign $(-1)^{(n+1)/3^s}$, to $1/c_1,1/c_2,1/c_3$ at that precision. These reciprocals sum to zero. The orbit thus supplies at least $s+1$ extra powers in either case, proving the claim.

Since $e_n$ is integral, no witness occurs. The cubic and signs violate the multiaffine, nonnegative spanning-tree structure. Proving a graph theorem by this route would require another graph constraint or a stronger observable.

[diagonal.py](diagonal.py) checks the coefficient divisibility and both expansions through $n=90$, and the valuation bound for the 91 eligible indices through $n=272$. The proof above covers all indices. See the [research priorities](research.md) for the separate prime-power question.
