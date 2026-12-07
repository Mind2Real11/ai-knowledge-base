# Tech Stack & Environment（技术栈与开发环境）

## 主力工作站环境
- **操作系统**：Linux（日常主开发环境，重度终端与命令行工作流）
- **本地常用工作空间约定**：
  - `/home/ying/robot_ws` — 机器人开发工作空间
  - `/home/ying/embodiedIntelligence_ws` — 具身智能相关工作空间
  - `/home/ying/project` — 综合与硬件工程目录（如嘉立创 EDA / 硬件协同项目）
  - `/home/ying/ai-knowledge-base` — 本个人 AI 知识库本地路径

## 编程语言
- **主力语言**：C / C++（嵌入式底层、ROS 2 节点、Qt 6）、Python（算法验证、ROS 2 脚本、MicroPython、AI 工具链）
- **辅助语言**：Bash / Shell（Linux 构建与自动化脚本）、HTML/CSS/JS（Qt WebEngine / Web OTA 前端交互）

## 机器人与仿真软件栈
- **核心中间件**：ROS 2（熟悉 ROS 2 Humble 生态、colcon 构建系统、URDF/Xacro）
- **移动导航**：Cartographer 2D SLAM、Nav2 导航栈
- **机械臂操作**：MoveIt 2、MoveIt Task Constructor (MTC) 避障规划与抓取放置
- **通信协议**：MQTT、UART 串口自定义帧协议、LoRa、WebSocket / HTTP

## 嵌入式与硬件平台
- **MPU / 边缘计算板**：RK3588 / ELF2（嵌入式 Linux）
- **MCU / 实时控制**：STM32（如 STM32F103 等）、NXP i.MX RT1021、ESP32-S3
- **RTOS 与固件框架**：FreeRTOS、MicroPython、自定义 UART Bootloader / OTA
- **执行机构与底盘**：麦克纳姆轮底盘、全向轮运动控制、多车视觉协同

## AI 与端云技术
- **端侧 AI**：板端大模型部署（RK3588 NPU / 边缘推理）
- **云端 AI 接口**：DeepSeek API、阿里云 DashScope ASR（语音识别）
- **日常 AI 协作工具**：Antigravity、Claude Code、Codex 及各大网页端大模型

## 待补充工具偏好（后续随时口头补充）
- [ ] 常用单片机开发工具链（如 Keil / STM32CubeIDE / CLion / PlatformIO / OpenOCD）：*（待补充）*
- [ ] 常用 PCB / 结构设计工具（如立创 EDA 等）：*（待补充）*
- [ ] 现役主力测试硬件型号清单：*（待补充）*
