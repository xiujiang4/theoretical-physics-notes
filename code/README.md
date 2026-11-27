# Exact enumeration of average mixing rank two

The census covers every connected simple graph up to isomorphism on one through ten vertices and every connected simple bipartite graph on eleven through fourteen vertices. The last column of `census.csv` counts the exact rank-two cases. The nine graph6 records in `rank_two.g6` give one representative of each isomorphism class found. The figures through order eight agree with Table 1 in [Coutinho, Godsil, Guo and Zhan (2018)](https://doi.org/10.37236/7867).

## Reproduce the enumeration

Build `geng` from [nauty 2.9.3](https://pallini.di.uniroma1.it/) and put it on the command path. The two verifier programs use a C++17 compiler supporting GCC/Clang popcount intrinsics and Python 3 with the standard library. From this directory in Bash, run

```bash
set -e -o pipefail
c++ -O3 -std=c++17 screen_walks.cpp -o screen_walks
for n in {1..10}; do
    geng -cq "$n" | ./screen_walks | python3 exact_rank.py > "all-$n.g6"
done
for n in {11..14}; do
    geng -cbq "$n" | ./screen_walks | python3 exact_rank.py > "bipartite-$n.g6"
done
cat all-{1..10}.g6 bipartite-{11..14}.g6 | diff - rank_two.g6
```

Both programs report the number of inputs and survivors on standard error. The final command checks the representative records, including their order and labelling, for the specified generator version. Using a different ordering or labelling calls for an isomorphism comparison. To compute ranks on a small stream independently of the screen, pipe the output of `geng` directly to `python3 exact_rank.py`.

## Why the screen preserves every rank-two graph

For real symmetric adjacency matrix $A$, let $S$ be the space of diagonals of symmetric real matrices $X$ that commute with $A$. Its dimension equals the rank of the average mixing matrix. One way to see the identity is to decompose a commuting symmetric matrix by eigenspaces. The space $S$ is spanned by $u\circ v$ over pairs of eigenvectors with the same eigenvalue. The column space of each Schur square of a spectral projector is the span of these vectors for that eigenvalue. These squares are positive semidefinite and sum to the average mixing matrix.

In particular $S$ contains $\mathbf 1$ and every $\operatorname{diag}(A^k)$. The screen first tries the degrees, closed walks of length three and closed walks of length four. It then adds lengths five through $n-1$ when present. It rejects a graph only when a $3\times3$ minor formed by the ones vector and two walk vectors is nonzero modulo $1{,}000{,}003$. An integer minor with nonzero residue is nonzero over the reals, giving $\dim S\ge3$. Surviving the screen only qualifies a graph for the second computation.

## Why the final rank is exact

Let $T(X)=AX-XA$ on symmetric matrices, and let $T_0$ denote its restriction to symmetric matrices with zero diagonal. The kernel of taking diagonals on $\ker T$ is exactly $\ker T_0$. Rank–nullity gives
```math
\dim S = \dim\ker T-\dim\ker T_0 = n-\operatorname{rank}T+\operatorname{rank}T_0 .
```
The Python program constructs both integer commutator matrices and obtains their ranks by elimination over the rationals with integer row operations. Repeated eigenvalues are included automatically.

## Construction certificates and figures

Run `python3 xor_witnesses.py` to build and certify five connected rank-two examples on 16 to 256 vertices, without external packages. It checks the connection sets, traverses each graph, and verifies that the integer character-block polynomials have simple, distinct roots across all blocks. The proof connecting these checks to ordinary average mixing rank is in the manuscript.

`python3 verify_unicyclic.py` checks all seven closed-walk count triples used in the unicyclic proof. To redraw the nine graphs in `rank_two_examples.png`, run `python3 draw_examples.py` with matplotlib and NetworkX installed. The drawing program reads the edge data from `rank_two.g6` and verifies the example names by graph isomorphism.
