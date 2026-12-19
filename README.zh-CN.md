<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/banner-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Jiangtao Wang — I build simulation & data pipelines | Autonomous driving / Embodied AI" width="100%">
</picture>

[English](README.md) · **简体中文**

我为**自动驾驶**与**具身智能**构建仿真、重建和评测流水线，把真实世界数据变成可复现的闭环基准。

[网站](https://cola1917.github.io/) · [GitHub](https://github.com/cola1917) · [贡献账本](CONTRIBUTIONS.md)

**当前：** 正在 review [Newton #5839](https://github.com/newton-physics/newton/pull/5839) — 凸包内点出发的凸-凸 MPR 种子。

## 开源贡献

<!-- BEGIN AUTO:SELECTED_CONTRIBUTIONS -->
**15 个已合并的上游 PR**，来自 Newton、MuJoCo Warp、PyPose 与 COLMAP。

**精选 PR 证据**

- **Newton:** [SolverSteel damping #5010](https://github.com/newton-physics/newton/pull/5010) · [IK tree indexing #4871](https://github.com/newton-physics/newton/pull/4871) · [Autodiff L-BFGS #4874](https://github.com/newton-physics/newton/pull/4874) · [Cloth matrix assembly #4942](https://github.com/newton-physics/newton/pull/4942)
- **MuJoCo Warp:** [Contact reductions #1853](https://github.com/google-deepmind/mujoco_warp/pull/1853)
- **PyPose:** [Lie-group broadcasting #439](https://github.com/pypose/pypose/pull/439)
- **COLMAP:** [BA thresholds #4892](https://github.com/colmap/colmap/pull/4892) · [CUDA diagnostics #4903](https://github.com/colmap/colmap/pull/4903)

[查看全部已合并 PR](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Acola1917) · [已核验贡献账本](CONTRIBUTIONS.md)

*以上仅列上游合并；个人仓库与 fork 合并在账本中单独列出。*
<!-- END AUTO:SELECTED_CONTRIBUTIONS -->

## 精选工程项目

**自动驾驶** —— 长尾挖掘、神经场景桥接、开环评测。

- **Trigger Engine** — 面向 Waymo Open Dataset 的可配置规则引擎（YAML DSL）：从轨迹、地图与交通灯信号中挖掘长尾交互，每个命中输出为带帧级证据的静态 viewer 案例。
- **NeuralSceneBridge** — 把 NVIDIA NuRec 神经场景重建（SensorsimService）桥接到下游仿真：渲染器交接、动态目标编辑与 RGB/LiDAR 诊断。
- **ClosedLoopBench** — 由 Scenario IR 驱动、搭载真实 TransFuser++ 推理的开环 CARLA / ROS2 测试；跨模态 A/B 把动态 LiDAR 故障追到根因（track pose 未被应用），而不是归咎于策略。

**具身智能** —— 视频到动作重定向、场景到资产重建、Sim2Real 数据生成。

- **Ego 演示重定向** — DaID：第一人称视频 → 手-物重建 → 联合优化（PHO）→ IK + CWS 接触重定向 → MPPI 物理搜索 → PPO 全身控制。*参考构建加速 4.41×（1,564 → 354 s，276 帧）；固定开发集装筐成功率 34.4% → 73.4%*
- **3D 重建与仿真资产** — RGB-D、3DGS、mesh 重建（单视频 SimFoundry 管线）并做成可仿真资产：伪影治理、可操作碰撞代理、多视角度量尺度、可微 Lambert + GGX PBR 材质。
- **仿真数据生成与 Sim2Real** — SIMPLE + CuRobo 规划 → G1 + O6/O7 演示（SONIC + WBC，MuJoCo 50 Hz）→ GR00T 微调 → 闭环评测。*1,000 条成功轨迹 · 仿真成功率 86.7% / 真机 60%，且无真机训练数据*

*项目描述与指标均为自述，未经独立核验对照公开运行记录；方法细节见[网站](https://cola1917.github.io/work/)与[贡献账本](CONTRIBUTIONS.md)。*

## 技术栈

- **物理与仿真：** MuJoCo · Newton · NVIDIA Warp · CARLA / ROS2 · NVIDIA NuRec
- **学习与控制：** PPO · GR00T / VLA · MPPI · CuRobo
- **几何与渲染：** COLMAP · 3DGS · RGB-D · 可微渲染 · PBR
- **工程：** Python · C++ · 确定性回归测试

## 链接

[GitHub](https://github.com/cola1917) · [网站](https://cola1917.github.io/) · [贡献账本](CONTRIBUTIONS.md)
