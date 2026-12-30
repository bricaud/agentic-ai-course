---
title: "Harness: get ready"
---
# Get ready for the harness exercises

Do this **before the lecture** (10 to 20 min). A harness is the program around a language model that lets it read files, run commands and use tools. You need one for the exercises.

## 1. Choose one option
{: #choose}

| Option | Choose it if | You need |
|---|---|---|
| [A. A project in a web chatbot](#web) | you do not want to install anything | an account, free is enough |
| [B. Claude Code, Codex or Antigravity](#cli) | you have an account that includes one of them | see the table below |
| [C. OMP with the UiT chatbot](#omp) | you want an open-source harness, or have no paid account | the key given in class |

With B or C you see every step the agent takes, so prefer them if you can. If the installation fails, use A or work with a partner.

## Option A. A project in a web chatbot
{: #web}

A project keeps files, instructions and chats together. The chatbot works on a copy of your files, not on your computer.

1. Create a project: [Claude](https://support.claude.com/en/articles/9517075-what-are-projects), [ChatGPT](https://help.openai.com/en/articles/10169521), or a [Gemini notebook](https://support.google.com/gemini/answer/16972047).
2. Do [step 2](#practice) below, then upload the three files `average.py`, `notes.md` and `temperatures.csv` to the project.

## Option B. Claude Code, Codex or Antigravity
{: #cli}

These run in a terminal. Follow the official page for your system:

| Harness | Install | Account | Start |
|---|---|---|---|
| **Claude Code** (Anthropic) | [Quickstart](https://code.claude.com/docs/en/quickstart) | paid plan or API credits, not the free plan | `claude` |
| **Codex** (OpenAI) | [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) | ChatGPT account, check that [your plan](https://learn.chatgpt.com/docs/pricing) includes it | `codex` |
| **Antigravity CLI** (Google) | [Getting started](https://antigravity.google/docs/getting-started?tab=cli) | Google account, the free plan has a weekly limit | `agy` |

## Option C. OMP with the UiT chatbot
{: #omp}

[OMP](https://omp.sh/) (oh-my-pi) is an open-source harness that works with many models. Here it uses a model running at UiT.

The **server address**, **model name** and **key** are shown in class. They are not on this page, because it is public.

1. [Install OMP](https://omp.sh/docs/install), then check it with `omp --version`.
2. In your home folder, open or create the file `.omp/agent/models.yml`. Add this, with the address from the slide:

```yaml
providers:
  uit:
    baseUrl: [SERVER ADDRESS]
    api: openai-completions
    apiKey: UIT_API_KEY
    disableStrictTools: true
    compat:
      supportsDeveloperRole: false
      reasoningContentField: reasoning
    discovery:
      type: openai-models-list
```

{:start="3"}
3. Leave `UIT_API_KEY` as it is: it is the *name* of the key. Put the key itself in a second file, `.omp/agent/.env`, also in your home folder:

```text
UIT_API_KEY=[KEY FROM THE SLIDE]
```

{:start="4"}
4. Check that OMP finds the model:

```text
omp models uit
```

{:start="5"}
5. Start it with the model name from the list:

```text
omp --approval-mode always-ask --model uit/[MODEL NAME]
```

**Important:** by default OMP runs every command without asking you. Keep `--approval-mode always-ask` for the exercises.

| Problem | Likely cause |
|---|---|
| Error 401 | the key is wrong, or its name is not the same in the two files |
| No answer, or a timeout | you are not on the UiT network |
| `omp` not found | open a new terminal |

### Take care of the key

- Do not share it, and do not put it in a chat, a screenshot or a Git repository. This is why it is in its own file, outside your projects.
- It is for this course only, and it will stop working afterwards.
- Do not send personal or confidential data to the model.

## 2. Get the practice folder
{: #practice}

[Download practice.zip]({{ '/assets/harness/practice.zip' | relative_url }}) and unzip it. With option B or C, open a terminal **in this folder** and start your harness there. Do not start it in your home folder: an agent can read what is around it.

You also need Python 3 with option B or C (`python --version` or `python3 --version`).

## 3. Test it
{: #test}

```text
List the files you can see and say in one sentence what each one is for. Do not change anything.
```

If the answer mentions `average.py`, `notes.md` and `temperatures.csv`, you are ready.
