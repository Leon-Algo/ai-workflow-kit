#!/usr/bin/env python3
"""微信助理绑定助手（LeonAIWorkflow）——确定性执行，消除 AI 提示词执行的漂移。

用法:
  python3 wechat_bind_helper.py check     # 只检测绑定状态（输出 JSON）
  python3 wechat_bind_helper.py launch    # 检测未绑定则拉起绑定页，然后轮询等待绑定完成
输出:
  {"status": "bound"|"unbound"|"launched_waiting"|"timeout", "detail": ...}
"""
import json
import os
import subprocess
import sys
import time

if sys.platform == "win32":
    BINDINGS = os.path.join(os.environ.get("USERPROFILE", ""), ".workbuddy", "agent-im-bindings.json")
    OPEN_CMD = ["cmd", "/c", "start", "", "workbuddy://channels"]
else:
    BINDINGS = os.path.expanduser("~/.workbuddy/agent-im-bindings.json")
    OPEN_CMD = ["open", "workbuddy://channels"]


def read_state():
    """返回 (bound: bool, raw: str)。文件不存在=未绑定。"""
    try:
        with open(BINDINGS, encoding="utf-8") as f:
            data = f.read()
    except OSError:
        return False, "{}"
    try:
        d = json.loads(data)
    except json.JSONDecodeError:
        return False, data[:200]
    text = json.dumps(d, ensure_ascii=False)
    # wechat/wx 通道且 status=bound
    bound = ("wechat" in text or '"wx"' in text) and '"bound"' in text
    return bound, text[:400]


def launch():
    try:
        subprocess.Popen(OPEN_CMD, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except Exception as e:
        print(json.dumps({"status": "launch_failed", "detail": str(e)}, ensure_ascii=False))
        return False


def wait_bound(poll_sec=10, max_polls=18):
    for i in range(max_polls):
        time.sleep(poll_sec)
        bound, raw = read_state()
        if bound:
            return {"status": "bound", "detail": f"detected at poll {i+1}/{max_polls}", "file": raw[:200]}
    return {"status": "timeout", "detail": f"no bound record after {max_polls} polls ({max_polls*poll_sec}s)"}


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    bound, raw = read_state()
    if cmd == "check":
        print(json.dumps({"status": "bound" if bound else "unbound", "file": raw[:200]}, ensure_ascii=False))
        return
    if cmd == "launch":
        if bound:
            print(json.dumps({"status": "bound", "detail": "already bound"}, ensure_ascii=False))
            return
        if not launch():
            return
        print(json.dumps({"status": "launched_waiting", "detail": "binding page opened, polling..."}, ensure_ascii=False))
        # 拉起后立即进入轮询（同进程持续检测，AI 只需等待本进程退出）
        result = wait_bound()
        print(json.dumps(result, ensure_ascii=False))
        return
    print(json.dumps({"status": "bad_command", "detail": "use: check | launch"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
