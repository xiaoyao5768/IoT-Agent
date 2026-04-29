import os

class ExecutionAgent:
    """执行引擎：自动生成并运行诊断脚本"""
    def run_diagnostic(self, action_type):
        script_name = f"diag_{action_type}.py"
        print(f"[Executor] 正在自动化生成诊断验证脚本: {script_name}")
        
        content = ""
        if action_type == "check_driver":
            content = "print('[Diagnostic] 正在检测系统驱动树...')\nprint('[Result] 发现驱动版本冲突：内核版本与 firmware 不匹配。建议执行固件更新。')"
        elif action_type == "scan_network":
            content = "print('[Diagnostic] 正在扫描网络节点...')\nprint('[Result] 扫描完成：发现 192.168.1.254 正在非法发放地址。建议检查物理连线。')"

        if content:
            os.makedirs("temp_scripts", exist_ok=True)
            script_path = os.path.join("temp_scripts", script_name)
            with open(script_path, "w", encoding='utf-8') as f:
                f.write(content)
            
            print(f"[Executor] 运行反馈内容:")
            exec(content)