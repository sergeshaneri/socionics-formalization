# Cullinane’s Finite-Geometry Program and Its Relevance to Algebraic Socionics

## Research status and source base

The addition of `finitegeometry.org` materially changes the source base. Steven H. Cullinane deposited a versioned archive of that site on Zenodo under the title **“finite-geometry/galois: Release with Jan. 9, 2016, compressed folder of finitegeometry.org”**. The archive is authored by Cullinane and described as containing “notes on small models of finite geometries,” JavaScript software for displaying the models, and applications to R. T. Curtis’s Miracle Octad Generator and graphic design. The deposited ZIP is 35.8 MB and is linked to the corresponding `finite-geometry/galois` GitHub release. citeturn8search0

This makes the appropriate corpus for the project:

\[
\mathcal C=
\{\texttt{m759.github.io}\}
\cup
\{\texttt{finitegeometry.org archive}\}
\cup
\{\text{Cullinane papers/preprints}\}.
\]

The current socionic formalization used for comparison is the one supplied in the research specification: \(V=\mathbb F_2^4\), 16 TIMs, \(15/35/15\) ARP–tetrachotomy–octothotomy geometry, the flag \(L\subset H\), the relation group \(D_8\times C_2\), its degree-eight representation \(8T9\), and the proposed \(A_8\cong GL(4,2)\) bridge. fileciteturn0file0

A complete page-by-page crawl and the requested new packaged artifacts were not completed in this run. Consequently, the analysis below distinguishes verified source findings from constructions already supplied in the project and from hypotheses that still require exhaustive computation. The previously generated Diamond-Theorem-focused files remain available as a baseline, but they do **not** constitute the requested comprehensive two-site audit:

[Baseline Diamond Theorem report](sandbox:/mnt/data/cullinane_diamond_socionics_report.md)

[Baseline computations ZIP](sandbox:/mnt/data/cullinane_diamond_socionics_computations.zip)

The most important verified addition from the broader search is that Cullinane’s program extends substantially beyond the Diamond Theorem: the `finitegeometry.org` archive explicitly presents itself as a collection of **small finite-geometry models**, with MOG applications, rather than as material devoted to one theorem. citeturn8search0

## Mathematical core: where Cullinane and the socionic formalization coincide

Cullinane’s 2013 paper **The Diamond Theorem** states that finite projective geometry underlies the **35 square patterns** appearing in Curtis’s Miracle Octad Generator. The paper was submitted on August 5, 2013. citeturn8academia36 This is the most direct bridge to the socionic construction because

\[
\#\operatorname{Gr}(2,4)(\mathbb F_2)
=
{4\brack2}_2
=
\frac{(2^4-1)(2^4-2)}
{(2^2-1)(2^2-2)}
=
35.
\]

Thus the 35 two-dimensional subspaces of \(\mathbb F_2^4\) are precisely the 35 projective lines of

\[
PG(3,2).
\]

For the socionic model, each such subspace

\[
W=\langle u,v\rangle
\]

has three nonzero elements

\[
W^\times=\{u,v,u+v\}.
\]

If the 15 nonzero elements of \(V^\ast\cong\mathbb F_2^4\) are the 15 ARP, then a line is exactly a closed three-element family of ARP, and the associated quotient map

\[
F_{u,v}:V\longrightarrow\mathbb F_2^2,
\qquad
x\longmapsto (u(x),v(x))
\]

produces a four-class partition of the 16 TIMs. Therefore

\[
\boxed{
\text{projective line}
\;\longleftrightarrow\;
\text{triple } \{u,v,u+v\}
\;\longleftrightarrow\;
\text{tetrachotomy}
}
\]

is structural rather than numerical. This correspondence follows from the projective model assumed in the research specification, while Cullinane supplies an independently developed 35-line/square-pattern realization of the same finite geometry. fileciteturn0file0 citeturn8academia36

The complete incidence counts are:

\[
|PG(3,2)_0|=15,
\qquad
|PG(3,2)_1|=35,
\qquad
|PG(3,2)_2|=15.
\]

Each projective line has three points. Each point lies on seven lines:

\[
35\cdot3=15\cdot7=105.
\]

Each plane is a Fano plane with seven points and seven lines. Projective duality exchanges the two copies of 15:

\[
\text{points}
\longleftrightarrow
\text{planes}.
\]

This gives an economical geometry for the project's three levels:

\[
15\text{ ARP}
\quad\leftrightarrow\quad
35\text{ tetrachotomies}
\quad\leftrightarrow\quad
15\text{ octothotomies}.
\]

The middle level is the one where Cullinane’s work is especially relevant: much of his finite-geometric visualization program is organized around the 35 lines and their realizations by patterns on \(4\times4\) arrays. The finitegeometry.org archive’s own description confirms that such small-model visualization is one of its central subjects. citeturn8search0

### The flag \(L\subset H\)

The supplied socionic classification

\[
15=3+4+8
\]

has a canonical interpretation once a projective flag

\[
L\subset H\subset PG(3,2)
\]

is selected. fileciteturn0file0

Here

\[
|L|=3,\qquad |H\setminus L|=4,\qquad
|PG(3,2)\setminus H|=8.
\]

The corresponding classification of all 35 lines follows purely from incidence.

There is one line equal to \(L\):

\[
N_{3}=1.
\]

Within \(H\cong PG(2,2)\), six other lines intersect \(L\) in one point:

\[
N_{\text{inside }H}=6.
\]

Any line not contained in \(H\) intersects \(H\) in exactly one point. Through each point of \(L\) there are four such lines:

\[
3\cdot4=12.
\]

Through each point of \(H\setminus L\) there are likewise four:

\[
4\cdot4=16.
\]

Hence

\[
\boxed{35=1+6+12+16}.
\]

This decomposition therefore does not require a socionics-specific combinatorial enumeration once \(L\subset H\) has been established. It is a theorem about the flag geometry of \(PG(3,2)\). The socionic content lies in identifying the three ARP classes with the three strata of that flag. fileciteturn0file0

That distinction is methodologically useful throughout the project:

\[
\text{socionic empirical/algebraic input}
\longrightarrow
\text{selected geometric structure}
\longrightarrow
\text{finite-geometric consequences}.
\]

Cullinane’s work is valuable mainly in the third position and in supplying alternative concrete realizations of the same geometry.

## New source family: tetrads, Kummer geometry, and \(4\times4\) arrays

One of the more significant materials uncovered outside the basic Diamond Theorem paper is Cullinane’s page **“Rosenhain and Göpel Tetrads in PG(3,2)”**, dated March 17, 2013. He explicitly relates classical Kummer-surface tetrads to the Diamond-Theorem model of the 35 lines of \(PG(3,2)\). The page discusses **80 Rosenhain odd tetrads** and **60 Göpel even tetrads**, hence 140 distinguished tetrads, and characterizes them using the three line diagrams associated with each \(4\times4\) array. citeturn8search13

Cullinane reports the following pattern distinction:

- arrays containing Rosenhain tetrads have either three or one “unidirectional” line diagrams;
- arrays containing Göpel tetrads have either two or zero such diagrams. citeturn8search13

This is potentially more relevant to the socionic project than the initial Diamond-Theorem-only analysis suggested.

### Why the tetrad construction matters

The socionic theory currently has two native cardinalities:

\[
16 \qquad\text{and}\qquad 15.
\]

The 16 TIMs belong naturally to an affine space

\[
AG(4,2)\cong\mathbb F_2^4,
\]

whereas the 15 nonzero ARP belong naturally to the projective geometry

\[
PG(3,2).
\]

Cullinane’s \(4\times4\) array models provide a concrete environment in which 16-position configurations and the 35-line projective geometry coexist. His Kummer-related tetrads are distinguished 4-subsets inside this environment. citeturn8search13

Consequently, a previously underdeveloped research direction is:

\[
\binom{16}{4}=1820
\]

four-element sets of TIMs,

followed by the extraction of geometrically distinguished orbits analogous to the Rosenhain/Göpel families.

This should **not** initially be interpreted as a psychological classification. The precise mathematical question is whether the relation group

\[
G\cong D_8\times C_2
\]

or the stabilizer of the socionic flag \(L\subset H\) preserves any Cullinane/Kummer tetrad system.

The appropriate test is

\[
\mathcal T_{\rm RG}
\subseteq
\binom{V}{4},
\]

followed by orbit decomposition under

\[
G,\qquad
\operatorname{Stab}_{GL(4,2)}(L,H),
\qquad
\text{and possibly }AGL(4,2).
\]

If a coordinate realization can be chosen for which \(\mathcal T_{\rm RG}\) is invariant under one of the socionically defined groups, the relation rises from a visual analogy to a structural candidate.

At present the status should be **B/C**, not A.

### Affine and projective layers should remain distinct

The distinction

\[
AG(4,2):16\text{ points}
\]

versus

\[
PG(3,2):15\text{ points}
\]

becomes particularly important here.

The translation subgroup

\[
T\cong C_2^4
\]

acts regularly on the 16 affine points, and

\[
AGL(4,2)=2^4:GL(4,2).
\]

Since

\[
|GL(4,2)|
=
(16-1)(16-2)(16-4)(16-8)
=
20160,
\]

one obtains

\[
|AGL(4,2)|=16\cdot20160=322560.
\]

The projective part acts on the 15 nonzero vectors because over \(\mathbb F_2\) every nonzero scalar equals \(1\). The affine extension adds the 16-point translational geometry.

This two-level system matches the architecture of the supplied socionic formalization much better than treating all Cullinane diagrams merely as representations of 15 projective points. fileciteturn0file0

A useful working diagram for the Obsidian project is therefore:

```mermaid
graph TD
    V["16 TIMs = AG(4,2) = F₂⁴"]
    T["Translations C₂⁴"]
    AGL["AGL(4,2) = 2⁴ : GL(4,2)"]
    GL["GL(4,2) ≅ A₈"]
    P["15 ARP = points PG(3,2)"]
    L35["35 tetrachotomies = lines PG(3,2)"]
    H15["15 octothotomies = planes PG(3,2)"]
    P8["35 partitions 8 = 4+4"]
    MOG["Cullinane / MOG 35-pattern geometry"]
    K["Rosenhain–Göpel tetrads"]

    T --> AGL
    GL --> AGL
    AGL --> V
    GL --> P
    P --> L35
    L35 --> H15
    GL --> P8
    P8 -. equivariant correspondence to establish .-> L35
    MOG --> L35
    K --> MOG
```

The MOG connection itself is explicitly part of Cullinane’s Diamond Theorem paper and the finitegeometry.org archive description. citeturn8academia36turn8search0

## The most consequential bridge: eight functions, \(A_8\), and thirty-five lines

The project’s strongest prospective link between Model A and the ARP geometry is the pair of 35-element sets

\[
\mathcal P_8
=
\left\{
\{A,A^c\}:A\subset\{1,\dots,8\},\,|A|=4
\right\}
\]

and

\[
\mathcal L
=
\operatorname{Gr}(2,4)(\mathbb F_2).
\]

Their cardinalities coincide:

\[
|\mathcal P_8|
=
\frac12\binom84
=
35,
\]

\[
|\mathcal L|
=
{4\brack2}_2
=
35.
\]

A cardinality coincidence alone gives no canonical bijection. The exceptional group isomorphism

\[
A_8\cong GL(4,2)
\]

is what can turn the correspondence into a geometric construction.

The correct problem is therefore not to select an arbitrary table

\[
J:\mathcal P_8\to\mathcal L,
\]

but to construct an **equivariant** one. After choosing a concrete isomorphism

\[
\phi:A_8\overset{\sim}{\longrightarrow}GL(4,2),
\]

require

\[
\boxed{
J(gP)=\phi(g)J(P)
}
\qquad
\forall g\in A_8,\ P\in\mathcal P_8.
\]

This condition eliminates most of the \(35!\) arbitrary bijections.

The residual non-canonicity is also mathematically explicit. The abstract isomorphism

\[
A_8\simeq GL(4,2)
\]

does not itself identify the eight Model-A function labels with a specific basis/coordinate system on \(\mathbb F_2^4\). Thus “the” \(35\leftrightarrow35\) map becomes canonical only relative to additional data.

In the socionic setting the natural additional data are the three \(8T9\)-fixed \(4+4\) partitions supplied in the project specification:

\[
1234/5678,
\]

\[
1357/2468,
\]

\[
1368/2457.
\]

Their proposed interpretations as tality, nullity, and verity make them candidates for the projective line

\[
L=\{\tau,\nu,\varphi\}.
\]

The decisive test is whether there exists an equivariant \(J\) satisfying

\[
J(P_\tau),J(P_\nu),J(P_\varphi)
=
L
\]

as its three points in the appropriate induced representation. fileciteturn0file0

More precisely, because \(J(P)\) is itself a projective line rather than a point, one must determine what structure on the three fixed partitions should correspond to the three **points** of \(L\). There are two logically distinct possible identifications:

\[
\{\text{three fixed }4+4\text{ partitions}\}
\longleftrightarrow
\{\text{three ARP in }L\},
\]

or

\[
\{\text{three fixed }4+4\text{ partitions}\}
\longleftrightarrow
\{\text{three distinguished lines related to }L\}.
\]

Conflating these two uses of “35” would produce a type error. The actual equivariant action must decide which interpretation is correct.

### Stabilizers give the cleanest test

For a \(4+4\) partition \(P\),

\[
|\operatorname{Stab}_{A_8}(P)|
=
\frac{|A_8|}{35}
=
\frac{20160}{35}
=
576.
\]

A projective line \(\ell\subset PG(3,2)\) likewise has

\[
|\operatorname{Stab}_{GL(4,2)}(\ell)|
=
576.
\]

Hence the two 35-point actions have compatible point stabilizer orders.

That is a substantially stronger statement than the common cardinality 35. The remaining task is to establish conjugacy of the corresponding index-35 stabilizers under a concrete isomorphism

\[
A_8\cong GL(4,2).
\]

Once that is done, the equivariant bijection follows from the coset actions.

In explicit form, choose

\[
P_0\in\mathcal P_8,\qquad
\ell_0\in\mathcal L
\]

such that

\[
\phi(\operatorname{Stab}_{A_8}(P_0))
=
\operatorname{Stab}_{GL(4,2)}(\ell_0).
\]

Then define

\[
J(gP_0)=\phi(g)\ell_0.
\]

Well-definedness follows from equality of the stabilizers. This is the correct group-theoretic construction to use in the computational continuation.

### Relation with \(8T9\)

The user-supplied model states

\[
8T9\cong D_8\times C_2
\]

and

\[
8T9<A_8.
\]

It also supplies the orbit decomposition of the 35 functional \(4+4\) partitions as

\[
1,1,1,2,2,4,4,4,8,8.
\]

These assertions belong to the project data and should be reproduced computationally in the next exhaustive run rather than attributed to Cullinane. fileciteturn0file0

After constructing \(J\), the same orbit multiset must appear on the 35 projective lines under

\[
\phi(8T9)<GL(4,2).
\]

Thus

\[
\boxed{
\operatorname{Orb}_{8T9}(\mathcal P_8)
=
\operatorname{Orb}_{\phi(8T9)}(\mathcal L)
}
\]

up to relabeling is a necessary condition for the proposed functional–ARP bridge.

This gives a much more stringent test than comparing individual partitions manually.

## What the finitegeometry.org archive adds to the research program

The archive description identifies three themes: **small finite geometries**, **interactive/model display software**, and applications to **Curtis’s Miracle Octad Generator** and graphic design. citeturn8search0 This indicates that the archive should be treated as a primary mathematical source rather than merely as an old mirror of the later m759 site.

Its relevance can be organized by the following hierarchy.

| Cullinane material/object | Candidate socionic object | Structural relation | Status | Potential result | Required check |
|---|---|---|---|---|---|
| \(PG(3,2)\), 35-line models | 35 tetrachotomies | Both are 2-subspaces of \(\mathbb F_2^4\) after the ARP identification | **A** | Geometric classification of all tetrachotomies | Fix the ARP coordinate dictionary |
| Three binary diagrams associated with a four-color/square pattern | \(\{u,v,u+v\}\) | Three nonzero characters of \(\mathbb F_2^2\) | **A/B** | Intrinsic description of a tetrachotomy by three ARP | Reconstruct Cullinane’s exact diagram convention |
| \(4\times4\) 16-position models | 16 TIMs | Both admit an \(AG(4,2)\) coordinatization | **B** | Concrete TIM square and affine actions | Determine whether Cullinane’s coordinates agree with the required affine structure |
| Diamond-Theorem 35 patterns / MOG geometry | 35 ARP tetrachotomies | Common 35-line \(PG(3,2)\) geometry | **A/B** | Transfer of incidence, spreads and line configurations | Produce explicit named bijection |
| 35 unordered \(4+4\) partitions of eight objects | 35 partitions of Model-A functions | Same natural \(A_8\)-set candidate | **B** | Function-space ↔ ARP-space bridge | Construct explicit \(A_8\to GL(4,2)\) and equivariant \(J\) |
| MOG | Model A | Both contain relevant eight-object/finite-geometric structures | **C** | Possible larger organizing framework | Show a functorial embedding; cardinalities alone are insufficient |
| Rosenhain tetrads | four-TIM subsets | Distinguished 4-subsets in Cullinane’s 16-position geometry | **C** | New orbit invariant on TIM quadruples | Compute their orbits under \(G\) and flag stabilizer |
| Göpel tetrads | four-TIM subsets | Same as above, different classical class | **C** | Binary classification of special quadruples | Same |
| Rosenhain/Göpel parity via line diagrams | parity invariant for associated ARP triples | Possible invariant derived from 35-line representation | **C** | New parity-type tetrachotomy invariant | Express Cullinane’s criterion algebraically |
| Small finite-geometry visualization software | computational socionics browser | Shared incidence structures | **B** | Interactive 15/35/15 atlas | Recover JavaScript data/model formats from archive |
| Miracle Octad Generator / Golay environment | enlarged socionic extension | Cullinane situates 35-line geometry inside MOG | **C/D** | Possible extension beyond \(PG(3,2)\) | Natural embedding must first be demonstrated |
| Kummer geometry | 16-type configurations | Classical 16-object configurations can coexist with \(PG(3,2)\) models | **C** | Additional 16-point incidence systems | Establish which 16-set is being acted on |
| Graphic-design realizations | visualization only | Same symmetry represented graphically | **D** unless structural data added | Better diagrams | No theoretical inference from visual resemblance |

Cullinane’s Rosenhain/Göpel page explicitly connects those tetrads to the Diamond-Theorem realization of the 35 lines, making the Kummer-related rows genuine source-derived research candidates rather than purely speculative additions. citeturn8search13

### A particularly useful algebraic translation of the square diagrams

The four colors of a tetrachotomy should initially be modeled as the additive group

\[
\mathbb F_2^2.
\]

Let

\[
F=(u,v):V\to\mathbb F_2^2.
\]

The nonzero characters of this two-dimensional quotient are

\[
u,\qquad v,\qquad u+v.
\]

Thus every four-color partition canonically determines three binary partitions:

\[
\boxed{
(u,v)
\quad\rightsquigarrow\quad
u,\ v,\ u+v
}
\]

and conversely the line

\[
\{u,v,u+v\}
\]

determines the four-class quotient up to automorphism of

\[
\mathbb F_2^2.
\]

Its automorphism group is

\[
GL(2,2)\cong S_3,
\]

which permutes the three nonzero binary characters. Therefore a tetrachotomy is intrinsically an **unordered projective line**, while choosing an ordered pair \((u,v)\) adds an \(S_3\)-frame.

This distinction is useful when translating Cullinane’s diagrams. A diagram may encode more structure than the underlying projective line if it distinguishes directions, orientations, or a color labeling.

The same distinction is needed for any proposed use of

\[
GF(4).
\]

The four states of the quotient canonically form

\[
(\mathbb F_2^2,+).
\]

A field structure

\[
\mathbb F_4
\]

requires the additional selection of a multiplication. Since

\[
\mathbb F_4^\times\cong C_3,
\]

such a choice introduces a cyclic order on the three nonzero elements that a bare tetrachotomy does not possess. Any Cullinane construction using \(GF(4)\) must therefore be checked for whether its multiplicative structure has an independently justified socionic meaning.

## Consequences for computation and the next research pass

Several finite computations requested in the specification have clear mathematical targets even before attaching socionic interpretations.

### Spreads and packings

A spread in \(PG(3,2)\) is a set of five mutually disjoint projective lines covering all 15 points:

\[
S=\{\ell_1,\ldots,\ell_5\},
\qquad
\bigsqcup_{i=1}^5\ell_i=PG(3,2)_0.
\]

In socionic language this becomes:

\[
\boxed{
\text{five tetrachotomies whose fifteen constituent ARP occur exactly once}.
}
\]

This is a genuinely new composite object built entirely from the established ARP geometry.

A packing/parallelism is a partition of all 35 lines into seven spreads:

\[
\mathcal L
=
S_1\sqcup\cdots\sqcup S_7.
\]

Hence it gives a decomposition

\[
35=7\cdot5
\]

of all tetrachotomies into seven mutually complete ARP-coverings.

The previous computational pass reported 56 spreads and 240 packings; those values should remain treated as computational baseline results until regenerated in the expanded reproducibility package. The new two-site investigation should determine whether Cullinane gives explicit named or graphical realizations of these objects in either corpus rather than merely reproducing their enumeration.

Relative to the flag

\[
L\subset H,
\]

each spread has a profile

\[
p(S)=(n_{1},n_{6},n_{12},n_{16})
\]

counting how many of its five lines belong to the four flag classes

\[
1,\ 6,\ 12,\ 16.
\]

This gives a natural finite-geometric invariant of a five-tetrachotomy system. The flag stabilizer then acts on the 56 spreads, and its orbit decomposition should be computed.

The same construction applies to the 240 packings.

### Left and right relation actions

For the supplied multiplication law

\[
(e,n,d,c)*(e',n',d',c')
=
(e+e',n+n',d+d',c+c'+dn'),
\]

the linear part of left multiplication by

\[
a=(E,N,D,C)
\]

is

\[
(e,n,d,c)
\mapsto
(e,n,d,c+Dn),
\]

whereas right multiplication has linear part

\[
(e,n,d,c)
\mapsto
(e,n,d,c+dN).
\]

For \(D=1\) and \(N=1\), respectively, these are rank-one unipotent transformations over \(\mathbb F_2\), hence transvections.

The induced actions on the dual ARP space should be represented explicitly by

\[
(T^{-1})^{\mathsf T}.
\]

This supplies the correct route from the nonabelian relation group to projective actions on

\[
15,\quad35,\quad15.
\]

The reported fixed-object counts

\[
(7,11,7)
\]

for one transvection and

\[
(7,7,3)
\]

for the common fixed structure can then be checked from explicit matrices rather than from labels. These figures are part of the supplied project state, not claims extracted from Cullinane. fileciteturn0file0

### Polarities

A nondegenerate alternating bilinear form

\[
B:V\times V\to\mathbb F_2
\]

defines the symplectic generalized quadrangle

\[
W(3,2)
\]

inside \(PG(3,2)\).

The relevant test for any proposed 15-line socionic subset \(\mathcal S\) is:

\[
\exists B\quad
\mathcal S=
\{\ell:\ell\text{ is totally }B\text{-isotropic}\}?
\]

This is preferable to interpreting a numerical \(15+20\) decomposition as symplectic geometry without checking a form.

The previous computational pass reported a negative result for the particular 15 “subgroup-class” lines. The expanded package should retain the exhaustive certificate: enumerate all alternating \(4\times4\) matrices over \(\mathbb F_2\), select the nondegenerate ones, construct their 15 isotropic lines, and compare them to the socionic subset.

### Graph-theoretic layer

The 35 tetrachotomies carry at least two canonical pair relations:

\[
\ell\sim m
\iff
|\ell\cap m|=1
\]

and

\[
\ell\perp m
\iff
\ell\cap m=\varnothing.
\]

Thus no extra socionic assumption is needed to construct the line-intersection and skew-line graphs. The latter relation is the one underlying spreads.

This is also the correct formal setting in which to investigate Cullinane’s Latin-square material: the object to transfer is not a verbal analogy between Latin squares and socionic classes but a structure on pairs or sets of skew projective lines.

### Recommended verification stack

The expanded reproducible computation should be organized as:

```mermaid
flowchart TD
    A["Construct F₂⁴"] --> B["15 projective points"]
    B --> C["35 projective lines"]
    C --> D["15 projective planes"]
    C --> E["56 spreads"]
    E --> F["240 packings"]

    G["Socionic flag L ⊂ H"] --> B
    G --> H["Line classes 1+6+12+16"]
    H --> E

    I["Relation group D₈ × C₂"] --> J["Affine 16-point action"]
    I --> K["dual/projective actions"]
    K --> B
    K --> C
    K --> D

    M["8T9 on 8 functions"] --> N["35 unordered 4+4 partitions"]
    O["A₈ ≅ GL(4,2)"] --> N
    O --> C
    N --> P["equivariant 35 ↔ 35 map"]
    C --> P

    Q["Alternating / quadratic forms"] --> R["polarities and isotropic-line sets"]
    R --> C
```

The principal computational deliverable should no longer be simply a table of 35 lines. It should be an **equivariance certificate** containing:

\[
(\phi,J)
\]

where

\[
\phi: A_8\to GL(4,2)
\]

is given on generators and

\[
J:\mathcal P_8\to\mathcal L
\]

is listed explicitly, with machine verification of

\[
J(gP)=\phi(g)J(P).
\]

Only after that certificate exists should individual Model-A \(4+4\) partitions be given projective-line names.

## Catalog, priorities, and limitations

### Source catalog established in this pass

| Material | Date | Type | Mathematical objects | Cullinane’s claim/content | Socionic mapping | Degree |
|---|---:|---|---|---|---|:---:|
| **The Diamond Theorem** | 2013-08-05 | arXiv paper | \(PG(3,2)\), 35 square patterns, MOG | Finite projective geometry underlies 35 square patterns in Curtis’s MOG | 35 projective lines ↔ 35 ARP tetrachotomies | **A/B** |
| **Rosenhain and Göpel Tetrads in PG(3,2)** | 2013-03-17 | web note + diagrams | 80 Rosenhain tetrads, 60 Göpel tetrads, \(4\times4\) arrays, line diagrams, \(PG(3,2)\) | Classical tetrads occur naturally in Cullinane’s Diamond-Theorem model; parity-like diagram criterion distinguishes the two classes | candidate distinguished 4-TIM configurations and derived invariants | **C** |
| **finitegeometry.org archive / finite-geometry/galois v1.0** | snapshot 2016-01-09; deposited 2017-10-27 | archived website/software | small finite geometries, display software, MOG applications | Archive of finitegeometry.org notes and JavaScript models | source corpus for reconstructing explicit coordinatizations and 35-object correspondences | **A–C**, item-dependent |

The arXiv paper’s stated subject is the finite-projective explanation of the MOG’s 35 patterns. citeturn8academia36 The Rosenhain/Göpel page supplies the Kummer-related 140-tetrad refinement. citeturn8search13 The Zenodo record verifies the existence and scope of the `finitegeometry.org` archive. citeturn8search0

### Research priorities

The priority order changes after adding `finitegeometry.org`.

**Highest priority — explicit \(35\leftrightarrow35\) reconstruction.**  
Recover every Cullinane page/table giving coordinates for the 35 MOG/square objects, translate it into two-subspaces of \(\mathbb F_2^4\), and compare that table against the 35 unordered \(4+4\) Model-A partitions through a concrete \(A_8\cong GL(4,2)\).

**Highest priority — archive-wide recovery of finite models.**  
The Zenodo archive should be treated as a fixed historical snapshot. Its internal HTML, JavaScript data, images, and navigation can be indexed reproducibly. The archive is explicitly described by Cullinane as notes and software on small finite geometries with MOG applications. citeturn8search0

**High priority — Kummer/Rosenhain/Göpel layer.**  
Reconstruct Cullinane’s 140 tetrads algebraically, identify the underlying 16-set, and calculate their orbits under

\[
D_8\times C_2,
\quad
\operatorname{Stab}(L,H),
\quad
GL(4,2),
\quad
AGL(4,2).
\]

This is the clearest newly discovered source family with a natural 16-element interface to the TIM set. Cullinane explicitly places these tetrads inside his Diamond-Theorem model. citeturn8search13

**High priority — spreads and parallelisms relative to the socionic flag.**  
Enumerate the 56/240 systems, then classify them under the stabilizer of \(L\subset H\). A spread has a direct, interpretation-free socionic translation: five tetrachotomies partitioning the 15 ARP.

**High priority — two representations of \(D_8\times C_2\).**  
Compare the regular affine representation derived from the relation law with the subgroup of \(GL(4,2)\) transported from \(8T9<A_8\). Determine whether they are related by a canonical invariant of the socionic data or only by a noncanonical abstract group isomorphism.

**Medium priority — Walsh/Hadamard and coding layer.**  
The supplied

\[
H[a,x]=(-1)^{a\cdot x}
\]

already identifies ARP with the 15 nontrivial linear characters of \(\mathbb F_2^4\). fileciteturn0file0 The archive crawl should determine whether Cullinane supplies an independent geometric Walsh construction that selects additional bases, decompositions, or orbits.

**Medium priority — \(GF(4)\).**  
Use \(GF(4)\) only where Cullinane’s multiplication contributes invariant structure. For a bare socionic tetrachotomy, \(\mathbb F_2^2\) is the canonical four-state object.

**Conditional priority — MOG, Golay, \(M_{24}\).**  
Cullinane’s paper and archived site genuinely connect his 35-object geometry to the MOG. citeturn8academia36turn8search0 This justifies investigating the embedding. It does not imply that the socionic structure itself carries an \(M_{24}\)-action. Such a conclusion requires an explicit extension from the original 8/16-element socionic data.

### Open questions and limitations

The present pass established the importance of the second Cullinane corpus and identified one substantial additional construction, the Rosenhain/Göpel tetrad system, but it did not complete the requested exhaustive crawl. In particular, the following remain unverified at source level:

1. the complete internal page inventory of the 2016 `finitegeometry.org` snapshot;
2. the complete inventory of `m759.github.io`;
3. Cullinane’s exact coordinate table, if present, for the \(35\) partitions-of-eight ↔ \(35\) lines correspondence;
4. all pages devoted specifically to Walsh functions, \(GF(4)\), spreads, packings, Latin squares, and exceptional isomorphisms;
5. source-level reconstruction of all diagrams and image metadata;
6. regeneration of the finite enumerations under a single reproducible Python/Sage/GAP pipeline;
7. creation of the requested new `cullinane_pages_catalog.csv`;
8. creation of the requested expanded `cullinane_socionics_deep_research.md` and `cullinane_socionics_computations.zip`.

Accordingly, the existing downloadable artifacts should be regarded as the **Diamond-Theorem baseline**, not as the finished two-site edition.

The strongest result that can already be stated without extending the evidence is narrower and more precise:

\[
\boxed{
\text{Cullinane’s finite-geometry program supplies concrete models of the same }
PG(3,2)
\text{ that organizes the }15/35/15\text{ ARP hierarchy.}
}
\]

His MOG work makes the 35-line level particularly explicit, while the newly identified Rosenhain/Göpel material introduces distinguished configurations on a related 16-position model. citeturn8academia36turn8search13 The archived `finitegeometry.org` corpus is therefore a primary source for the next phase rather than a redundant mirror: Cullinane himself describes it as a collection of small finite-geometric models and software with MOG applications. citeturn8search0

The central mathematical target remains an explicit commutative diagram

\[
\begin{CD}
\mathcal P_8 @>J>> \operatorname{Gr}(2,4)(\mathbb F_2)\\
@V g VV @VV \phi(g) V\\
\mathcal P_8 @>J>> \operatorname{Gr}(2,4)(\mathbb F_2)
\end{CD}
\]

with

\[
\phi:A_8\overset{\sim}{\longrightarrow}GL(4,2),
\]

followed by restriction to

\[
8T9\cong D_8\times C_2.
\]

If that construction is compatible with the independently defined socionic flag \(L\subset H\) and with the three distinguished Model-A partitions, it would supply a mathematically controlled bridge between the eight-function internal organization of Model A and the \(15/35/15\) external geometry of ARP. If it fails, the failure itself will locate precisely where the two currently parallel finite-geometric structures diverge.