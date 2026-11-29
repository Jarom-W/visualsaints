"""Gmail transport using the signed-in Codex app server's public MCP tool-call protocol."""

import json
import subprocess
from pathlib import Path


class Gmail:
    def __enter__(self):
        self.process = subprocess.Popen(
            ["codex", "app-server", "--listen", "stdio://"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
        self.sequence = 0
        try:
            self.request(
                "initialize",
                {"clientInfo": {"name": "visual_saints_editor", "version": "1"}},
            )
            self.write({"method": "initialized", "params": {}})
            self.thread = self.request(
                "thread/start",
                {
                    "cwd": str(Path.cwd()),
                    "sandbox": "read-only",
                    "ephemeral": True,
                    "approvalPolicy": "never",
                },
            )["thread"]["id"]
            return self
        except BaseException:
            self.close()
            raise

    def close(self):
        self.process.terminate()
        try:
            self.process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()

    def __exit__(self, *exc):
        self.close()

    def write(self, msg):
        self.process.stdin.write(json.dumps(msg) + "\n")
        self.process.stdin.flush()

    def request(self, method, params):
        self.sequence += 1
        self.write({"id": self.sequence, "method": method, "params": params})
        for raw in self.process.stdout:
            msg = json.loads(raw)
            if "method" in msg:
                if "id" in msg:
                    raise RuntimeError(
                        "Mailbox requires interactive action: " + msg["method"]
                    )
                continue
            if msg.get("id") == self.sequence:
                if "error" in msg:
                    raise RuntimeError(str(msg["error"])[:500])
                return msg["result"]
        raise RuntimeError("Codex app server disconnected")

    def call(self, name, **args):
        result = self.request(
            "mcpServer/tool/call",
            {
                "server": "codex_apps",
                "threadId": self.thread,
                "tool": "gmail." + name,
                "arguments": args,
            },
        )
        if result.get("isError"):
            raise RuntimeError(
                name + " failed: " + str(result.get("content", ""))[:500]
            )
        if result.get("structuredContent") is not None:
            return result["structuredContent"]
        return json.loads(result["content"][0]["text"])
