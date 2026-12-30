"""A mini-harness: everything needed to turn a chatbot into an agent.

It needs Python 3.9 or later, no packages, and any OpenAI-compatible server.
Settings (environment variables): HARNESS_URL, HARNESS_KEY, HARNESS_MODEL.
Run:  python mini_harness.py "your task"
"""
import inspect, json, os, re, subprocess, sys, urllib.request
from pathlib import Path

URL = os.environ.get("HARNESS_URL", "http://localhost:11434/v1")
KEY = os.environ.get("HARNESS_KEY", "none")
MODEL = os.environ.get("HARNESS_MODEL", "")
MAX_STEPS = 15


# ---------- 1. The tools: ordinary Python functions ----------
def list_files(folder="."):
    """List the files in a folder."""
    return "\n".join(sorted(p.name for p in Path(folder).iterdir()))

def read_file(path):
    """Read a text file and return its content."""
    return Path(path).read_text(encoding="utf-8")

def write_file(path, text):
    """Create a text file, or replace all of its content."""
    Path(path).write_text(text, encoding="utf-8")
    return f"Wrote {len(text)} characters to {path}"

def run_command(command):
    """Run a shell command and return what it prints."""
    done = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    return f"exit code {done.returncode}\n{done.stdout}{done.stderr}"

TOOLS = {f.__name__: f for f in (list_files, read_file, write_file, run_command)}
ASK_FIRST = {"write_file", "run_command"}


# ---------- 2. The system prompt: how the model learns about the tools ----------
def system_prompt():
    tools = "\n".join(f"- {name}{inspect.signature(f)}: {f.__doc__}" for name, f in TOOLS.items())
    return f"""You are an agent working in the folder {Path.cwd()} on {sys.platform}.
You can use these tools:
{tools}

To use a tool, first write one sentence about what you want to find out or do, then write:
<tool>{{"name": "read_file", "args": {{"path": "notes.txt"}}}}</tool>
Use one tool at a time, then stop. You will receive the output between <result> tags.
When the task is finished, answer without any <tool> tag."""


# ---------- 3. The model: text in, text out ----------
def call_model(messages):
    body = json.dumps({"model": MODEL, "messages": messages}).encode()
    headers = {"Content-Type": "application/json", "Authorization": f"Bearer {KEY}"}
    request = urllib.request.Request(f"{URL}/chat/completions", body, headers)
    with urllib.request.urlopen(request, timeout=300) as response:
        return json.load(response)["choices"][0]["message"]["content"] or ""


# ---------- 4. The execution: from text to action ----------
def run_tool(call_text):
    try:
        call = json.loads(call_text, strict=False)
        name, args = call["name"], call.get("args", {})
        if name in ASK_FIRST:
            print(f"\n[PERMISSION] {name}: {json.dumps(args, indent=2, ensure_ascii=False)}")
            if input("Allow? [y/N] ").strip().lower() != "y":
                return "The user refused this action."
        return str(TOOLS[name](**args))[:10_000]
    except Exception as error:
        return f"Error: {type(error).__name__}: {error}"


# ---------- 5. The loop ----------
def agent(task):
    messages = [{"role": "system", "content": system_prompt()},
                {"role": "user", "content": task}]
    for step in range(1, MAX_STEPS + 1):
        answer = call_model(messages)
        found = re.search(r"<tool>(.*?)</tool>", answer, re.DOTALL)
        if found:
            answer = answer[:found.end()]
        messages.append({"role": "assistant", "content": answer})
        print(f"\n===== STEP {step}: MODEL =====\n{answer}")
        if not found:
            break
        result = run_tool(found.group(1))
        messages.append({"role": "user", "content": f"<result>\n{result}\n</result>"})
        print(f"\n===== STEP {step}: HARNESS =====\n{result}")
    else:
        print(f"\nStopped after {MAX_STEPS} steps.")
    Path("transcript.json").write_text(json.dumps(messages, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) < 2 or not MODEL:
        sys.exit('Set HARNESS_MODEL, then run: python mini_harness.py "your task"')
    agent(" ".join(sys.argv[1:]))
