import random

class MonitorAgent:
    """模拟监控系统日志的 Agent"""
    def __init__(self, log_path):
        self.log_path = log_path

    def start_monitoring(self):
        print("[Monitor] 正在监控网络设备状态...")
        # 模拟产生一个随机故障日志
        faults = [
            "kernel: [ 123.45] ath10k_pci 0000:01:00.0: failed to receive control response",
            "dnsmasq[1234]: DHCP packet received on eth0 which has no address",
            "kernel: [ 567.89] Out of memory: Kill process 999 (python)"
        ]
        with open(self.log_path, "w", encoding='utf-8') as f:
            f.write(random.choice(faults))
        print(f"[Monitor] 检测到异常日志记录。")