# Tech Stack & Workstation Environment

## Primary Development Environment
- **Operating System**: Linux (primary workstation OS; CLI-first workflow)
- **Local Workspace Layout**:
  - `/home/ying/robot_ws` — Mobile robotics & ROS 2 workspace
  - `/home/ying/embodiedIntelligence_ws` — Embodied AI & manipulation workspace
  - `/home/ying/project` — Hardware / PCB & integrated systems projects
  - `/home/ying/ai-knowledge-base` — Portable personal AI context repository

## Programming Languages
- **Core**: C, C++ (embedded systems, ROS 2 nodes, Qt 6), Python (robotics scripting, AI pipelines, MicroPython)
- **Supporting**: Bash / Shell automation, TypeScript / JavaScript / HTML / CSS (Qt WebEngine / WebChannel UIs & Web OTA dashboards)

## Robotics & Embodied AI Stack
- **Middleware & Build**: ROS 2 (Humble), `colcon`, URDF / Xacro
- **SLAM & Navigation**: Cartographer 2D, Nav2
- **Manipulation**: MoveIt 2, MoveIt Task Constructor (MTC)
- **Protocols**: MQTT, custom framed UART, LoRa, WebSocket / REST

## Embedded Linux & Hardware Platforms
- **Edge Compute / MPU**: Rockchip RK3588 / ELF2 (Embedded Linux)
- **MCUs & Real-Time Control**: STM32 (STM32F103, etc.), NXP i.MX RT1021, ESP32-S3
- **RTOS & Firmware**: FreeRTOS, MicroPython, custom UART bootloaders & wireless OTA
- **Actuation & Mobility**: Mecanum and omnidirectional wheel kinematics, multi-robot visual coordination

## AI & Cloud/Edge Stack
- **Edge Inference**: On-board LLM and vision deployment on embedded Linux / NPU hardware
- **Model & Speech APIs**: LLM APIs, streaming ASR integration
- **AI Agent Workflow**: Antigravity, Claude Code, Codex, and major web LLM platforms
