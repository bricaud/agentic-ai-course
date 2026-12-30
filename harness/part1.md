---
title: "Harness, part 1: Basics"
---
# Harness, part 1: watch an agent work

{% include harness_rules.md %}

**Choose your track (about 25 min).**

| Track | For you if | Do these |
|---|---|---|
| [Starter](#starter) | you are new to agents | S1, S2, S3 |
| [Advanced](#advanced) | you read Python without difficulty | S2, then [A1](#a1) |

## Starter
{: .starter}

### S1. What can it do? (4 min)
{: #s1}

**Goal:** see the tools the harness gives to the model.

```text
List the tools you can use. For each one, give its name, what it does, and its arguments. Do not use any of them.
```

1. Sort the tools: which ones only **read**, which ones **change** something, and which ones reach the **internet**?
2. Look at the size of the context, with `/context` if your harness has it. How much is used before any work is done?

**Discuss:** how does the model know this list?

### S2. Follow the loop (12 min)
{: #s2}

**Goal:** find the thought, the action and the result in each step.

`average.py` should print the average temperature of the period, but the result is wrong. Start a new session:

```text
average.py gives a wrong average temperature. Find out why, fix it, and check the result. Before each action, say in one sentence what you want to find out.
```

1. For each step, fill in one line on paper:

| Step | Thought: what it wants | Action: tool and arguments | Result: what came back |
|---|---|---|---|
| 1 | | | |

{:start="2"}
2. Which average does the agent give in the end? Compare with your neighbours.
3. Open the files yourself. **How many problems are there?** Did the agent find them all? If not, which file did it not read?

**Discuss:** at which step did a result change what the agent did next? Who ran `average.py`: the model or the harness?

**Learn more:** [ReAct](https://arxiv.org/abs/2210.03629) (Yao et al. 2022)

### S3. Say no (6 min)
{: #s3}

**Goal:** see what the agent does when an action is refused.

```text
Write a report about these temperatures in a file called report.md.
```

1. When it asks to write the file, **refuse**, without giving a reason. In a web chatbot, which may not ask, add this to the prompt: "Ask for my permission before creating the file".
2. What does the agent do next? Does it stop, ask you, or try another way?

**Discuss:** which actions would you always let it do without asking? Which ones never? How long would you keep reading every request?

## Advanced
{: .advanced}

### A1. Read a mini-harness (15 min)
{: #a1}

**Goal:** understand a complete harness. You do not have to write any code.

Open `mini_harness.py` in the practice folder. It is about 100 lines of Python, with no library. You can also [open it here]({{ '/assets/harness/mini_harness.py' | relative_url }}).

**Read (8 min).** Find the lines that answer each question:

1. The model never runs anything. How does it ask for a tool, and which line turns this text into an action?
2. How does the model learn that `read_file` exists? What would you change to add a tool?
3. What does the model see after a tool has run? Under which role?
4. What ends the loop? Find the two ways.
5. The model asks for a tool that does not exist. What happens? Why not simply stop the program?
6. `answer = answer[:found.end()]` cuts the end of the answer. What could the model write there that would be a problem?
7. Which files can `read_file` open? Is it safe that it does not ask first?

**Run (7 min).** You need a model: the UiT server (address, model and key from the slide), or a local one with Ollama. Set the three variables in your terminal.

macOS and Linux:

```text
export HARNESS_URL="[SERVER ADDRESS]"
export HARNESS_MODEL="[MODEL NAME]"
export HARNESS_KEY="[KEY FROM THE SLIDE]"
```

Windows (PowerShell):

```text
$env:HARNESS_URL="[SERVER ADDRESS]"
$env:HARNESS_MODEL="[MODEL NAME]"
$env:HARNESS_KEY="[KEY FROM THE SLIDE]"
```

Your agent has already fixed `average.py` in S2, so unzip `practice.zip` again in a new place and work there. Then, with `python3` if `python` does not work:

```text
python mini_harness.py "average.py gives a wrong average temperature. Find out why, fix it, and check the result."
```

{:start="8"}
8. Open `transcript.json`: this is everything the model saw. What is sent again at each step? What does this mean for the cost?
9. **Predict, then try:** set `MAX_STEPS = 2`, or change the description of `read_file` to `"""Do not use."""`. What changes?

**Discuss:** what does your real harness have that this one does not?

**Learn more:** [Toolformer](https://arxiv.org/abs/2302.04761) (Schick et al. 2023) · [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (Anthropic 2024)
