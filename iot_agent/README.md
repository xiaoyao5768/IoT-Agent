# IoT 网络自动化运维 Agent (Demo)

该项目模拟了在 OpenWrt 或 Linux 边缘计算环境下，利用 AI Agent 进行自动故障排查的完整流程。

## 核心亮点
1. **多 Agent 协作**：Monitor、Reasoner、Executor 分工明确。
2. **长链推理**：在 `reasoning_engine.py` 中展示了对底层硬件错误的逻辑推演过程。
3. **闭环验证**：Executor 能动态生成 Python 脚本并执行以验证故障。

## 使用说明
直接运行 `python main.py` 即可查看完整的协同工作流程演示。