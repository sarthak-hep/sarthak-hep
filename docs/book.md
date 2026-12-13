# Elements of Topology, Differential Geometry and General Relativity for Physicists: A Mathematica-based Tutorial Approach

Balasubramanian Ananthanarayan, Souvik Bera, Subhasish Chakrabarty, Souradeep Das, Amitabha Lahiri, Suhas Sheikh and **Sarthak Talukdar**

[Read the book on arXiv](https://arxiv.org/abs/2608.23266) · [Companion repository](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica) · [Chapter guide](#chapter-guide) · [Research portfolio](https://github.com/sarthak-hep)

We wrote this book for physics students who want to work through the calculations as they read. The 47 notebooks range from testing whether a collection of sets forms a topology to deriving the Friedmann equations.

## The Hopf fibration

![One, two and ten fibres of the Hopf fibration projected into three dimensions.](hopf.svg)

**Why does following the same vector field from two different starting points produce linked circles?** In Appendix A.2, we start at 40 equally spaced points on the circle $(3\cos\alpha,3\sin\alpha,1)$ and integrate the field numerically. The final plot in the [Mathematica notebook](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/hopf_fibration_visualization.nb) shows the full family. The drawing above singles out one fibre, adds the fibre from the opposite starting point, then shows every fourth fibre.

There is a short way to check which path the numerical solution should follow. Write a point of the unit three-sphere as a pair of complex numbers $(z_0,z_1)$. The Hopf map in equation (A.33) is

$$
p(z_0,z_1) = (2 z_0 \overline{z_1},\, |z_0|^2-|z_1|^2).
$$

Multiplying both coordinates by the same phase leaves the map unchanged. Let that phase run from $1$ around the unit circle and back. The resulting orbit is a circle on the three-sphere, all of whose points have the same image under $p$.

To see the linking, take the two coordinate circles $(e^{it},0)$ and $(0,e^{it})$. Stereographic projection from $(0,i)$ sends the first to the unit circle in the horizontal plane and the second to the vertical axis, with the projection point at infinity. The axis pierces the disc bounded by the first circle exactly once. Moving the two base points continuously without letting them coincide keeps the fibres disjoint, so every distinct pair has the same linking number in magnitude.

### Check a starting point

For a starting point labelled by the angle $\alpha$, take

$$
(z_0,z_1) = \frac{e^{it}}{11}\left(6e^{i\alpha},2+9i\right).
$$

The squared norm is $(36+4+81)/121=1$. Projecting to three dimensions gives

$$
\mathbf{r}(t)=\frac{(\Re z_0,\Im z_0,\Re z_1)}{1-\Im z_1}.
$$

At $t=0$ the denominator is $2/11$, so the curve starts at precisely $(3\cos\alpha,3\sin\alpha,1)$. At $t=2\pi$ it returns there. A further check is to differentiate the projection. Writing $\mathbf{r}=(x,y,z)$ gives

$$
2\frac{d\mathbf{r}}{dt} = (2xz-2y,\, 2x+2yz,\, 1-x^2-y^2+z^2).
$$

For $A=R=1$ this is exactly the numerator of the notebook’s vector field. Its positive denominator drops out when we normalise the tangent. The notebook uses arc length, so the numerical solution and the phase parametrisation follow the same curve at different speeds.

## Chapter guide

The links below follow the chapter map on pages 17–20 of the revised manuscript. Each link opens the original file in our shared repository.

**Running the notebooks.** [Download the repository as a ZIP](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/archive/refs/heads/main.zip), extract it and leave the `Packages` directory alongside the notebooks. Open a notebook in Mathematica and evaluate its cells in order. We used version 12.3. For the Berry curvature visualisation, check the [additional requirements](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica#requirements).

[Topology](#topology) · [Differential geometry](#differential-geometry) · [General relativity](#general-relativity) · [Appendix](#appendix)

### Topology

| Chapter | Topic | Mathematica notebooks |
| --- | --- | --- |
| 1 | Topological spaces | [Topology axioms](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Topology.nb) · [Finite spaces](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/topspacediag_nelements.nb) |
| 2 | Maps and continuity | [Open covers](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Cover.nb) · [Compactness](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Heine%20Borel.nb) |
| 3 | Homotopy | [Paths and maps](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Homotopy.nb) |

### Differential geometry

| Chapter | Topic | Mathematica notebooks |
| --- | --- | --- |
| 4 | Manifolds | [Manifolds and charts](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Manifold_examples.nb) · [Stereographic projection](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Stereographic_Projection.nb) |
| 5 | Tangent vectors and tangent spaces | [Tangent vectors](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Tangent_vector.nb) · [Tangent space demonstrations](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Tangent_space.nb) |
| 7 | Vector fields | [Vector fields](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Vector_fields.nb) · [Torus](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/torus-vector-field.nb) · [Integral curves](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Integral_curve.nb) |
| 8 | Pullback and pushforward | [Pullback](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/pullback-1.nb) · [Pushforward](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Push_forward.nb) |
| 9 | Lie brackets and Lie algebras | [Commutators](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Lie-bracket-matrix.nb) |
| 10 | Local flows | [Local flows](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/localflow.nb) |
| 11 | Lie derivative | [Lie derivatives](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/LieDerivative.nb) · [Examples with Ricci](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Lie_Derivative_Schutz.nb) |
| 12 | Tensors | [Tensor Lie derivatives](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Tensor-Lie.nb) |
| 13 | Differential forms | [Wedge products](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Forms.nb) |
| 14 | Exterior derivative | [Computing exterior derivatives](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Exterior-derivative.nb) · [Closed and exact forms](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/exactform.nb) |
| 16 | Metric tensor | [Metrics and inner products](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Metric3d.nb) |
| 17 | Hodge duality | [Hodge star](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Hodge.nb) · [Cross products](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/mukhi.nb) |
| 18 | Maxwell equations | [Maxwell’s equations](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Maxwell.nb) |
| 19 | Stokes’ theorem | [Vector calculus](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Vector-calculus.nb) · [Spherical coordinates](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/SphericalCoordinates.nb) · [Examples of Stokes’ theorem](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Stokesexamples.nb) |
| 20 | Lie groups | [SU(2)](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Introduction%20to%20SU2.nb) · [SO(3)](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/SO%283%29.nb) · [SU(3)](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Introduction%20to%20SU3.nb) |
| 22 | One-parameter subgroups | [Rotations](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/rotations.nb) |
| 23 | Fibre bundles, connections and curvature | [Connection and curvature forms](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/connection-curvature-test.nb) |

### General relativity

| Chapter | Topic | Mathematica notebooks |
| --- | --- | --- |
| 24 | Geodesics in two dimensions | [A flat example](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Geodesic_example_2D.nb) · [Great circles](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/PolarGeodesic2D.nb) |
| 24 | Curvature and the Einstein tensor | [Riemann and Ricci tensors](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/riemann-ricci-scalar.nb) · [Christoffel symbols and curvature](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/christoffel-curvature-geodesic-einstein.nb) |
| 24 | Schwarzschild spacetime | [Deriving the metric](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/schwarzschildmetric.nb) · [Curvature tensors](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Schwarzschild_tensors.nb) · [Geodesics](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/SchwarzschildGeodesic.nb) |
| 24 | Friedmann equations | [Friedmann equations](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/FRW.nb) |

**Can empty space be curved?** In section 24.7, compute the Riemann tensor outside a spherical mass and contract it. The Ricci tensor vanishes in vacuum even though the Riemann tensor has nonzero components. This is a useful check on the Schwarzschild calculation.

### Appendix

| Chapter | Topic | Mathematica notebooks |
| --- | --- | --- |
| A | Perron–Frobenius theorem | [Nonnegative matrices](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Perron-Frobenius.nb) |
| A.1 | Berry curvature and Chern numbers | [Spin in a magnetic field](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/berrymagnetic.nb) · [Haldane model](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/berry_curvature.nb) · [3D visualisation](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/Visualize_Berry_curvature_z.nb) |
| A.2 | Hopf fibration | [Linked circles](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica/blob/main/hopf_fibration_visualization.nb) |

[Citation and package credits](https://github.com/diffgeo-topology-mathematica/DiffGeo_Topology_in_Mathematica#how-to-cite) · [Back to the portfolio](https://github.com/sarthak-hep)
