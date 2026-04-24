import os
import signal
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone


def execute_command(command):
    """执行命令并返回进程对象"""
    try:
        # 使用shell=True保持重定向符功能
        process = subprocess.Popen(
            command,
            shell=True,
            stdout=sys.stdout,
            stderr=sys.stderr,
            bufsize=1,
            start_new_session=True,  # 支持进程组信号处理
        )
        return process
    except FileNotFoundError:
        print(f"\n❌ 错误: 命令 '{command.split()[0]}' 未找到", flush=True)
        sys.exit(127)
    except Exception as e:
        print(f"\n⚠️ 未知错误: {str(e)}", flush=True)
        sys.exit(1)


def get_beijing_time():
    """获取东八区（北京时间）"""
    utc = datetime.now(timezone.utc)
    beijing_tz = timezone(timedelta(hours=8))
    return utc.astimezone(beijing_tz)


def format_time(seconds):
    """格式化时间为天、时、分、秒组合"""
    if seconds <= 0:
        return "0.000秒"

    # 计算各时间单位
    days, rem = divmod(seconds, 86400)  # 1天=86400秒
    hours, rem = divmod(rem, 3600)  # 1小时=3600秒
    minutes, seconds = divmod(rem, 60)  # 1分钟=60秒

    # 智能组合时间单位
    parts = []
    if days >= 1:
        parts.append(f"{int(days)}天")
    if hours >= 1 or parts:  # 如果有天则显示小时（即使为0）
        parts.append(f"{int(hours)}时")
    if minutes >= 1 or parts:  # 如果有天/小时则显示分钟（即使为0）
        parts.append(f"{int(minutes)}分")

    # 总是显示秒（含毫秒）
    parts.append(f"{seconds:.3f}秒")
    return "".join(parts)


def main():
    if len(sys.argv) < 2:
        print("错误：请指定要执行的命令", flush=True)
        print(f'用法: {sys.argv[0]} "<command> [args...]"', flush=True)
        sys.exit(1)

    # 注册Ctrl+C信号处理
    def handle_sigint(signum, frame):
        print("\n🛑 接收到中断信号，终止子进程...", flush=True)
        os.killpg(os.getpgid(process.pid), signal.SIGINT)
        time.sleep(2)
        if process.poll() is None:
            os.killpg(os.getpgid(process.pid), signal.SIGKILL)
        sys.exit(130)

    signal.signal(signal.SIGINT, handle_sigint)

    # 获取并打印开始时间
    start_datetime = get_beijing_time()
    start_time = time.perf_counter()
    print(f"🕒 开始时间: {start_datetime.strftime('%Y-%m-%d %H:%M:%S')} (UTC+8)", flush=True)

    # 获取完整命令字符串
    command = " ".join(sys.argv[1:])
    print(f"🚀 执行命令: {command}", flush=True)

    # 记录开始时间并执行
    start_time = time.perf_counter()
    process = execute_command(command)

    # 等待进程结束
    return_code = process.wait()
    # 获取并打印结束时间
    end_time = time.perf_counter()
    end_datetime = get_beijing_time()
    elapsed = end_time - start_time
    print(f"🕒 结束时间: {end_datetime.strftime('%Y-%m-%d %H:%M:%S')} (UTC+8)", flush=True)

    # 输出结果
    status = "✅ 成功" if return_code == 0 else f"❌ 失败 (退出码: {return_code})"
    print(f"{status} | 执行时间: {format_time(elapsed)}", flush=True)


if __name__ == "__main__":
    main()
