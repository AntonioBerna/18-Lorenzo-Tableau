import os
import argparse
import platform
import tempfile

PF_CONF = "/etc/pf.conf"

def run_cmd(cmd: str):
    print(f"-> {cmd}")
    return os.system(cmd)

def open_firewall_linux(port: int):
    print(f"[Linux] Opening port {port} with ufw...")
    run_cmd(f"sudo ufw allow {port}")

def close_firewall_linux(port: int):
    print(f"[Linux] Closing port {port} with ufw...")
    run_cmd(f"sudo ufw delete allow {port}")

def open_firewall_macos(port: int):
    print(f"[macOS] Opening port {port} with pf...")
    rule = f"pass in proto tcp from any to any port {port}\n"

    with tempfile.NamedTemporaryFile("w", delete=False) as tmp:
        tmp.write(rule)
        tmp_path = tmp.name

    run_cmd(f"sudo pfctl -f {PF_CONF}")
    run_cmd(f"sudo pfctl -a my_python_rules -f {tmp_path}")

    os.remove(tmp_path)

def close_firewall_macos(port: int):
    print(f"[macOS] Closing port {port}...")
    run_cmd(f"sudo pfctl -f {PF_CONF}")

def detect_os():
    system = platform.system().lower()
    if "linux" in system:
        return "linux"
    elif "darwin" in system:
        return "macos"
    return "unknown"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Cross-platform firewall port opener/closer.")
    parser.add_argument("-p", "--port", type=int, default=3000, help="Port number to open/close (default: 3000)")
    args = parser.parse_args()

    port = args.port
    os_type = detect_os()

    if os_type == "linux":
        open_firewall = open_firewall_linux
        close_firewall = close_firewall_linux
    elif os_type == "macos":
        open_firewall = open_firewall_macos
        close_firewall = close_firewall_macos
    else:
        raise SystemExit("❌ Unsupported OS")

    open_firewall(port)
    input(f"Press Enter to close port {port}...")
    close_firewall(port)
    print(f"✅ Port {port} closed")