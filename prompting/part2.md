---
title: "Prompting, part 2: Advanced"
---
# Prompting, part 2: plans and questions

You will prepare a one-page website about yourself, or an online CV. It is a mock-up, so nothing goes online. The website is only the excuse: the exercise is about two ways of working with a chatbot, **asking for a plan** and **letting it question you**.

**Before you start**

- **Share only what you would put on a public page.** No address, phone number or birth date, and nothing private about family or friends. You can also invent a person and answer for them.
- If your chatbot does not show the page it made, save the code as `index.html` and open it in your browser.
- **Check the context regularly**, for example after each step, to see how it grows. Use the context command if your tool has one, such as `/context` in Claude Code. Many chatbots on the web do not show it.

**Five steps, about 30 min:** [think](#step0), [plan](#step1), [answer questions](#step2), [build](#step3), [write it down](#step4).

## Step 0. Think first, without the chatbot (4 min)
{: #step0}

On paper, or in a text file:

1. Choose **one** purpose: **work** (a CV or portfolio), **hobby** (your club, your music, your trips), or **family and friends**.
2. Who will visit the page, and what should they do or remember afterwards? "Everyone" is not an answer.
3. List what the page should contain, and one thing you leave out on purpose.
4. Sum it up in two or three sentences. This is **your idea**: you will paste the same text in every chat.

## Step 1. With and without a plan (8 min)
{: #step1}

**Goal:** see what a plan changes.

1. **Without a plan.** In a new chat:

```text
Make a one-page website about me, as a single HTML file.
[YOUR IDEA]
```

{:start="2"}
2. **With a plan.** While the first chat is working, open a second one. If your tool has a plan mode, use it (for example `/plan` in Claude Code or Antigravity). Otherwise, ask for the plan:

```text
I want a one-page website about me.
[YOUR IDEA]

Make a plan first: the sections in order, what each one says to my visitors, and the visual style.
List the assumptions you made about me. Do not write any code until I approve the plan.
```

{:start="3"}
3. Compare the plan with your own list from Step 0. What did it add? What did it miss? Keep both chats open, and **do not approve the plan yet**.

**Discuss:** where did the first chat make the same assumptions without telling you?

**Learn more:** [Plan-and-solve prompting](https://arxiv.org/abs/2305.04091) (Wang et al. 2023)

## Step 2. Let the chatbot interview you (9 min)
{: #step2}

**Goal:** let the model find what you forgot to say.

1. In a third chat, ask the chatbot to question you (or use the [grill-me skill](#skill), see below):

```text
I want a one-page website about me.
[YOUR IDEA]

Before doing anything, interview me about this idea. Ask one question at a time, 8 questions at most, and start with the ones that would change the page most.
Recommend an answer to each question. Challenge me if something is vague or does not suit my visitors.
Do not write any code.
```

{:start="2"}
2. Answer briefly, and **disagree with the recommended answer at least twice**. "I don't know" is also a good answer.
3. Ask for the plan:

```text
Now make the plan: the sections in order, what each one says to my visitors, and the visual style.
List the assumptions you made about me. Do not write any code until I approve the plan.
```

{:start="4"}
4. Compare this plan with the one from Step 1.

**Discuss:** which question changed your plan most? Which one was useless? Which decision had you made without noticing?

**Learn more:** [How to use grill-me](https://github.com/mattpocock/skills/blob/main/docs/productivity/grill-me.md) (Matt Pocock) · [Let Claude interview you](https://code.claude.com/docs/en/best-practices) (Anthropic)

### Option: use the grill-me skill
{: #skill}

A skill is a text file with instructions that the chatbot loads when you need them. The grill-me skill runs a more demanding interview than the prompt above: it asks several questions per round, and each round builds on your earlier answers.

**Install it:**

| You use | What to do |
|---|---|
| **Claude** | [Download grill-me.zip]({{ '/assets/skills/grill-me.zip' | relative_url }}). In the settings, turn on code execution and file creation. Then upload the file [as a skill](https://support.claude.com/en/articles/12512180-use-skills-in-claude). |
| **Gemini** | [Download grill-me.zip]({{ '/assets/skills/grill-me.zip' | relative_url }}) and [upload it on the Skills page](https://support.google.com/gemini/answer/17094296). You need a personal account, and Keep Activity turned on. |
| **Google Antigravity** | Nothing to install: type [`/grill-me`](https://antigravity.google/docs/slash-commands/). |
| **Another chatbot**, or the upload fails | Paste the text below at the start of your chat, instead of naming the skill. |

<details markdown="1">
<summary>Text of the skill</summary>

~~~~text
{% include skills/grill-me.txt %}
~~~~

</details>

The skill is by [Matt Pocock](https://github.com/mattpocock/skills) (MIT licence).

**Use it:** in a new chat, send this instead of the first prompt of Step 2, then continue in the same way. Type `/grill-me` if your chatbot suggests it, or simply name the skill:

```text
Use the grill-me skill on this idea: I want a one-page website about me.
[YOUR IDEA]

We have little time: 3 rounds at most, and 4 questions per round. Do not write any code.
```

## Step 3. Correct, approve, build (4 min)
{: #step3}

**Goal:** decide which preparation was worth it.

1. In the third chat, change at least one thing in the plan, then approve it:

```text
Change this in the plan: [YOUR CORRECTION]
Then I approve it. Build the page as a single HTML file. Use only facts I gave you, and write "TO COMPLETE" where something is missing.
```

{:start="2"}
2. Show your partner this page and the one from the first chat, without saying which is which. Which one suits your visitor better?

**Discuss:** for which tasks would you ask for a plan? For which ones would you ask for an interview? When is it a waste of time?

## Step 4. Write it down, then read it (5 min)
{: #step4}

**Goal:** see what the chatbot keeps from your work, and judge it.

1. In the chat where you built the page:

```text
Record this project in a markdown file called PROJECT.md, for someone who will continue it without seeing our conversation. Include:
- a summary of the project: its goal, its visitors, and the decisions we made with their reasons,
- a description of each file,
- my preferences, as you understood them from our conversation.
```

{:start="2"}
2. Open the file and read all of it. If your chatbot cannot create files, read the text in the chat.
3. Mark what is wrong, what is missing, and what you never said.

**Discuss:** is the file simpler or more complex than you expected? Would you have written something similar yourself? What would you remove? Are the preferences really yours, and are you comfortable with what the file says about you?

**Learn more:** [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) (Anthropic, see the part on `CLAUDE.md`)

## All together (3 min)
{: #discussion}

- Which question from the chatbot would you now ask yourself in Step 0?
- Did the interview improve your idea, or did it replace it with the model's recommendations?
- What does the chatbot company now know about you that is not on the page?
