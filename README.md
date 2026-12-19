<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/banner-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Jiangtao Wang — I build simulation & data pipelines | Autonomous driving / Embodied AI" width="100%">
</picture>

**English** · [简体中文](README.zh-CN.md)

I build simulation, reconstruction, and evaluation pipelines for **autonomous driving** and **embodied AI**, turning real-world data into reproducible closed-loop benchmarks.

[Site](https://cola1917.github.io/) · [GitHub](https://github.com/cola1917) · [Contribution Ledger](CONTRIBUTIONS.md)

**Now:** reviewing [Newton #5839](https://github.com/newton-physics/newton/pull/5839) — convex-convex MPR seeding from the hull interior point.

## Open Source Contributions

<!-- BEGIN AUTO:SELECTED_CONTRIBUTIONS -->
**15 merged upstream PRs** across Newton, MuJoCo Warp, PyPose, and COLMAP.

**Selected PR evidence**

- **Newton:** [SolverSteel damping #5010](https://github.com/newton-physics/newton/pull/5010) · [IK tree indexing #4871](https://github.com/newton-physics/newton/pull/4871) · [Autodiff L-BFGS #4874](https://github.com/newton-physics/newton/pull/4874) · [Cloth matrix assembly #4942](https://github.com/newton-physics/newton/pull/4942)
- **MuJoCo Warp:** [Contact reductions #1853](https://github.com/google-deepmind/mujoco_warp/pull/1853)
- **PyPose:** [Lie-group broadcasting #439](https://github.com/pypose/pypose/pull/439)
- **COLMAP:** [BA thresholds #4892](https://github.com/colmap/colmap/pull/4892) · [CUDA diagnostics #4903](https://github.com/colmap/colmap/pull/4903)

[View All Merged PRs](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Acola1917) · [Verified contribution ledger](CONTRIBUTIONS.md)

*Upstream merges only above; personal repositories and fork merges are listed separately in the ledger.*
<!-- END AUTO:SELECTED_CONTRIBUTIONS -->

## Selected Engineering Projects

**Autonomous driving** — long-tail mining, neural-scene bridging, open-loop evaluation.

- **Trigger Engine** — a configurable rule engine (YAML DSL) over Waymo trajectories, maps, and traffic-light signals that mines long-tail interactions and renders each hit as a static viewer case with frame-level evidence.
- **NeuralSceneBridge** — bridges NVIDIA NuRec neural-scene reconstructions (SensorsimService) into downstream simulation: renderer handoff, dynamic-object editing, and RGB/LiDAR diagnostics.
- **ClosedLoopBench** — an open-loop CARLA / ROS2 test driven by Scenario IR with a real TransFuser++ model in the loop; cross-modal A/B testing traced a dynamic-LiDAR failure to its root cause (track pose never applied) instead of the policy.

**Embodied AI** — video-to-motion retargeting, scene-to-asset reconstruction, Sim2Real data generation.

- **Ego Demonstration Retargeting** — DaID: egocentric video → hand–object reconstruction → joint optimization (PHO) → IK + CWS contact retargeting → MPPI physical search → PPO whole-body control. *Reference construction 4.41× faster (1,564 → 354 s over 276 frames); basket success 34.4% → 73.4% on a fixed development set*
- **3D Reconstruction & Simulation Assets** — RGB-D, 3DGS, and mesh reconstruction (single-video SimFoundry pipeline) turned into simulation-ready assets: artifact cleanup, manipulable collision proxies, multi-view metric scale, and differentiable Lambert + GGX PBR.
- **Simulation Data Generation & Sim2Real** — SIMPLE + CuRobo planning → G1 + O6/O7 demonstrations (SONIC + WBC, MuJoCo at 50 Hz) → GR00T fine-tuning → closed-loop evaluation. *1,000 successful trajectories · 86.7% simulation / 60% real-robot success with no real-robot training data*

*Project descriptions and metrics are self-reported and have not been independently verified against public run records; method detail on [the site](https://cola1917.github.io/work/) and in [CONTRIBUTIONS.md](CONTRIBUTIONS.md).*

## Technical Stack

- **Physics & simulation:** MuJoCo · Newton · NVIDIA Warp · CARLA / ROS2 · NVIDIA NuRec
- **Learning & control:** PPO · GR00T / VLA · MPPI · CuRobo
- **Geometry & rendering:** COLMAP · 3DGS · RGB-D · differentiable rendering · PBR
- **Engineering:** Python · C++ · deterministic regression testing

## Links

[GitHub](https://github.com/cola1917) · [Site](https://cola1917.github.io/) · [Contribution Ledger](CONTRIBUTIONS.md)
