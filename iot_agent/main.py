from monitor import MonitorAgent
from reasoning_engine import ReasoningEngine
from executor import ExecutionAgent
import os

def main():
    log_path = "system_logs.log"
    monitor = MonitorAgent(log_path)
    reasoner = ReasoningEngine()
    executor = ExecutionAgent()

    # Step 1: 监控
    monitor.start_monitoring()

    # Step 2: 推理分析
    if not os.path.exists(log_path):
        return
    with open(log_path, "r", encoding='utf-8') as f:
        log_content = f.read()
    
    analysis = reasoner.analyze(log_content)
    
    print("\n--- Agent 推理决策链条 ---")
    for step in analysis['reasoning_steps']:
        print(step)
    print(f"最终判定根因: {analysis['root_cause']}\n")

    # Step 3: 执行修复/验证
    if analysis['action'] != "none":
        executor.run_diagnostic(analysis['action'])

if __name__ == "__main__":
    main()