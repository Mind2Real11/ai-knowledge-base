# Project Portfolio Summary（代表项目与工程履历速览）

> 汇总自 GitHub (`@Mind2Real11`) 过往代表性工程与竞赛项目，供 AI 快速了解我熟悉的技术深度与架构模式。

## 机器人系统与综合嵌入式竞赛

### 1. 无人机移动起降基站（2026 全国大学生嵌入式芯片与系统设计竞赛）
- **仓库**：`Mind2Real11/embedded-competition-2026`
- **技术栈**：ROS 2、RK3588 / ELF2、C++、Qt 6、STM32、麦克纳姆轮底盘
- **核心内容**：集成移动机器人自主导航、Qt 6 本地触控交互终端与 STM32 麦克纳姆轮全向移动底盘控制的实车联调系统。

### 2. 双车视觉协同搬运（第 21 届全国大学生智能汽车竞赛 · 蚂蚁搬家）
- **仓库**：`Mind2Real11/smartcar-ant-moving-2026`
- **技术栈**：NXP RT1021、MicroPython、机器视觉、多车通信与运动协同
- **核心内容**：基于 RT1021 平台的双车视觉识别定位与协同搬运控制方案。

## 机械臂规划与移动机器人仿真/实车

### 3. Panda 机械臂避障规划与抓取放置 (`moveit2-panda-mtc`)
- **仓库**：`Mind2Real11/moveit2-panda-mtc`
- **技术栈**：ROS 2 Humble、MoveIt 2、MoveIt Task Constructor (MTC)
- **核心内容**：基于 ROS 2 Humble 环境实现机械臂场景避障运动规划与多阶段抓取放置任务编排。

### 4. 移动机器人构建与实验 (`articubot_one`)
- **仓库**：`Mind2Real11/articubot_one`
- **技术栈**：ROS 2、移动底盘建模与导航控制

## 底层固件与硬件系统设计

### 5. STM32F103 + ESP32-S3 Web OTA 固件升级系统
- **仓库**：`Mind2Real11/stm32f103-esp32s3-ota-bootloader`
- **技术栈**：STM32F103 (自定义 Bootloader)、ESP32-S3 (Web 服务与桥接)、UART 串口升级协议
- **核心内容**：通过 ESP32-S3 提供 Web 端固件上传页面，经 UART 引导 STM32F103 完成远程无线 OTA 固件更新。

### 6. 车载冰箱电子综合设计 (`CUIT-Vehicle-Refrigerator`) & `CDIO_Project`
- **仓库**：`Mind2Real11/CUIT---Electronic-Integrated-Design-Experiment-Course---Vehicle-Refrigerator`、`Mind2Real11/CDIO_Project`
- **核心内容**：面向具体硬件控制指标的电子系统综合设计与软硬件协同实现。
