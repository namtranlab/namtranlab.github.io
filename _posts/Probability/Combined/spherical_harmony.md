# Uniform on Sphere

## Question

To draw a random point on the unit sphere in three dimensions, take three independent standard normal variables $X_1,X_2,X_3$ and divide by their length $r=\sqrt{X_1^2+X_2^2+X_3^2}$. Show that the point $\left(\frac{X_1}r,\frac{X_2}r,\frac{X_3}r\right)$ is uniformly distributed on the sphere, and find the variance of each coordinate.

Assume “uniform on the sphere” means the distribution is unchanged by every rotation.

Asked at: Citadel.
Difficulty: Hard.

## Hint

1. Write the joint density of $(X_1,X_2,X_3)$. Does it depend on the direction of the vector, or only on its length?
2. What happens to that density under a rotation? What does this imply for the normalized vector?
3. For the variance, find the mean of each coordinate by symmetry. Then use the fact that the three squared coordinates add up to 1.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

Let $U=(U_1,U_2,U_3)=\left(\frac{X_1}r,\frac{X_2}r,\frac{X_3}r\right)$.

### 1. The Gaussian density depends only on length

$$
f(x_1,x_2,x_3)=\frac1{(2\pi)^{3/2}}e^{-(x_1^2+x_2^2+x_3^2)/2}=\frac1{(2\pi)^{3/2}}e^{-|x|^2/2}.
$$

Rotations preserve length, so the vector $X=(X_1,X_2,X_3)$ has the same distribution as any rotation $QX$ of it.

### 2. Show that the direction is uniform

Normalizing commutes with rotation: $\frac{QX}{|QX|}=Q\frac X{|X|}$. Since $QX$ has the same distribution as $X$, the point $QU$ has the same distribution as $U$ for every rotation $Q$. The only distribution on the sphere that is unchanged by every rotation is the uniform one, so

$$
\boxed{U\text{ is uniform on the unit sphere}}.
$$

The vector is nonzero with probability 1, so the normalization is always defined.

### 3. Find the mean of each coordinate

Flipping the sign of $X_1$ does not change its distribution, so $U_1$ and $-U_1$ have the same distribution, giving $\mathbb E[U_1]=0$. The same holds for $U_2$ and $U_3$.

### 4. Find the variance of each coordinate

The squared coordinates always add to 1, and by symmetry they have the same expectation:

$$
\mathbb E[U_1^2]+\mathbb E[U_2^2]+\mathbb E[U_3^2]=1\quad\Longrightarrow\quad\mathbb E[U_i^2]=\frac13.
$$

With mean zero,

$$
\operatorname{Var}(U_i)=\boxed{\frac13}.
$$

### 5. Interpret the result

The standard normal is the only distribution with independent coordinates that is also rotation invariant, which is why this recipe works and, for example, three independent uniforms on $(-1,1)$ do not: their cube favors the corners. In $d$ dimensions the same argument gives $\operatorname{Var}(U_i)=\frac1d$.

</details>
