---
title: "Harness, part 2: Advanced"
---
# Harness, part 2: give your agent a new tool

{% include harness_rules.md %}

You will read some real skills, add a tool to your harness, see when the agent uses it, and then let the agent improve its own instructions. The agent writes the code, you decide and check.

**Start with [E1](#e1), then choose your track (about 25 min in total).** Not finished? Do the last exercise of your track at home.

| Track | For you if | Do these |
|---|---|---|
| Starter | you are new to agents | [E1](#e1), [S1](#s1), [S2](#s2), [S3](#s3) |
| Advanced | you did the mini-harness in part 1 | [E1](#e1), [S1](#s1), then [A1](#a1) |

**Get one more file:** [february.csv]({{ '/assets/harness/february.csv' | relative_url }}). Save it in the practice folder, or upload it to your project.

## Everyone
{: #everyone}

### E1. Read real skills (6 min)
{: #e1}

**Goal:** see that a skill is only text, and how a good one is organised. Nothing to install or run.

Open these four skills by [Matt Pocock](https://github.com/mattpocock/skills), and read each `SKILL.md`. On GitHub, click **Code** above the text to see the file as the agent gets it:

| Skill | What it is for | Read |
|---|---|---|
| `grill-me` | the agent questions you about a plan | [SKILL.md](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/productivity/grill-me/SKILL.md) |
| `grill-with-docs` | the same, and it writes documents on the way | [SKILL.md](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/grill-with-docs/SKILL.md) |
| `handoff` | pass the work to a new session | [SKILL.md](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/productivity/handoff/SKILL.md) |
| `teach` | teach you something over several sessions | [folder](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/productivity/teach), SKILL.md only down to "Philosophy" |

1. **Structure.** Every `SKILL.md` has two parts. What is in the block between the `---` lines, and what comes after it?
2. **`grill-me` and `grill-with-docs`** are almost empty. Where are the real instructions? Find and read [that skill](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills/productivity/grilling). Why not copy its text into both?
3. **`handoff`.** Which information must it leave out, and why? When would you use it instead of `/compact`?
4. **`teach`.** What are the other `.md` files in the folder for? How does the agent remember, in the next session, what you have learned?
5. **Who starts it?** Find the line `disable-model-invocation: true`. Which of the skills you read does not have it? Compare its description with the one of `grill-me`: who is each one written for?

**Discuss:** which sentence in these skills would you copy into your own prompts?

**Learn more:** [How to use grill-me](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/docs/productivity/grill-me.md) · [Skills in Claude Code](https://code.claude.com/docs/en/skills)

## Starter
{: .starter}

### S1. Make a tool (12 min)
{: #s1}

**Goal:** turn a check that you would forget into a tool that the agent finds by itself.

A tool can be very simple: a **script** that does the work, and a **skill**, a short text that tells the agent when and how to use it. Skills go in a folder that your harness reads:

| Harness | Skills folder, in the practice folder |
|---|---|
| Claude Code | [`.claude/skills/`](https://code.claude.com/docs/en/skills) |
| Codex | [`.agents/skills/`](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity | [`.agents/skills/`](https://antigravity.google/docs/skills) |
| OMP | [`.omp/skills/`](https://omp.sh/docs/skills) |
| Web chatbot | no folder: ask for the two files, then add them to the project |

1. **Before the tool.** In a new session, ask the question and write down the answer:

```text
What was the average temperature in february.csv?
```

{:start="2"}
2. **Look at `february.csv` yourself.** What is wrong with it?
3. **Make the tool.** In another new session:

```text
Create a skill called check-data in [SKILLS FOLDER]. It has two files:
- check_data.py: a Python script, without extra packages, that takes a CSV file and prints missing values, duplicate dates and values that look impossible. It must not change the file.
- SKILL.md: a name, a one-sentence description of when to use the skill, and short instructions to run the script and report the problems before giving any result.
Show me the two files, then test the script on temperatures.csv.
```

{:start="4"}
4. Read the script and the description before you accept them.
5. **After the tool.** Restart your harness and ask the question of step 1 again, **without mentioning the tool**. Did the agent use it? Is the answer better?

**Discuss:** the script does nothing that the model could not do alone. What do you gain?

### S2. The description is a prompt (5 min)
{: #s2}

**Goal:** see how the agent chooses a tool.

1. In `SKILL.md`, replace the description with `A useful script.` Start a new session and ask the question of S1 again. Does the agent still use the skill?
2. Write the best description you can, in one sentence. Test it, and compare with a partner.

**Discuss:** the agent has 50 tools with long descriptions. What are the two problems?

**Learn more:** [Writing effective tools for AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (Anthropic 2025)

### S3. Let the agent improve itself (6 min)
{: #s3}

**Goal:** do one step of self-improvement, with you as the judge.

1. In the session where the agent answered your question:

```text
Look back at what you did in this session. What was wrong, slow or useless? Propose ONE change to the check-data skill that would help next time. Show the change and explain it. Do not apply it before I agree.
```

{:start="2"}
2. Accept or refuse. If you accept, test it in a new session with the same question.

**Discuss:** how do you know that the new version is better, and not only different? What would you need to let this run 100 times without you?

## Advanced
{: .advanced}

### A1. Improve the mini-harness, and measure it (13 min)
{: #a1}

**Goal:** a very small version of the Darwin Gödel Machine: change the harness, keep the change only if a test says it is better.

You do not write the code: your real harness does.

1. **Choose the test first.** Unzip `practice.zip` again, to start from the original files. Write three questions about the practice files, with answers that you have checked yourself. For example, the correct average in `temperatures.csv`.
2. Run `mini_harness.py` on each question. Note if the answer is right, and the number of steps.
3. Ask your real harness for a new version:

```text
Read mini_harness.py and transcript.json, the record of its last run. Propose ONE small change that would help it answer correctly or in fewer steps. Explain why, then write the new version to mini_harness_v2.py. Do not modify mini_harness.py, and do not remove the permission question.
```

{:start="4"}
4. Read the difference, then run your three questions on the new version. Do you keep it?

**Discuss:** are three questions enough? Run the same version twice: do you get the same result? What could an agent do to improve its score without becoming better? Why does the prompt forbid removing the permission question?

**Learn more:** [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) (Zhang et al. 2025) · [AIDE](https://arxiv.org/abs/2502.13138) (Jiang et al. 2025)
