# Cheesecake Geometry

## Question

How can a round cheesecake be cut with exactly three straight cuts to produce eight identical pieces?

Assume the cheesecake is a solid cylinder of uniform height, each cut is a single flat plane, and the pieces are not moved between cuts. “Identical” means congruent: the same shape and size.

Asked at: Citadel.
Difficulty: Easy.

## Hint

1. Try using only vertical cuts, looking down from above. What is the most pieces three straight lines can make in a disc, and can they all be equal?
2. A cut does not have to be vertical. Which direction has not been used yet?
3. First make 4 equal pieces with two cuts, then think about how one more cut could double every piece at once.

Try these steps before revealing the solution.

## Result

<details>
<summary>Show answer and full explanation</summary>

### 1. Why vertical cuts alone fail

Seen from above, three vertical cuts are three straight lines across a disc. Three lines can make at most 7 regions, and those regions are not all the same shape. Three lines through the center make only 6 equal wedges. So eight identical pieces need a different idea.

### 2. Make four equal wedges

Cut vertically through the center, then cut vertically through the center again at a right angle to the first cut. This gives 4 identical quarter-wedges, each a quarter of the cylinder.

### 3. Use the third dimension

Make the third cut **horizontal**, parallel to the base and exactly halfway up the cake. It passes through all four wedges at once and splits each into a top half and a bottom half of the same shape.

### 4. State the answer

$$
\boxed{\text{two perpendicular vertical cuts through the center, then one horizontal cut halfway up}}
$$

This gives 8 congruent pieces, each a quarter-wedge of half the height.

### 5. Interpret the result

The trick is to stop thinking of the cake as a flat disc. A horizontal plane meets every existing piece, so a single cut can double the number of pieces, which no vertical cut can do here.

</details>
