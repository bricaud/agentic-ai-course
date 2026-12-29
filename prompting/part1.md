---
title: "Prompting, part 1: Basics"
---
# Prompting, part 1: Basics

{% include rules.md %}

**Choose your track (about 25 min).** Both start by asking a model to roll a die. If you finish early, take any other exercise.

| Track | For you if | Do these first |
|---|---|---|
| [Starter](#starter) | you use chatbots now and then | [S0](#s0), S1, S4, S6 |
| [Advanced](#advanced) | you use chatbots every day | [A0](#a0), A1 |

## Starter
{: .starter}

### S0. Warm-up: ask a model to roll a die (5 min)
{: #s0}

**Goal:** see that a prompt does not give *an answer*, but a probability for every possible next token.

1. Look inside a model. Open **one** of these two pages. Both run a small model in your browser:
   - [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): GPT-2 (2019), trained on web pages. The first load can take a while. Settings: temperature, top-k, top-p. Prompts of 11 words at most.
   - [How LLMs work](https://www.mlvisualization.com/visualizations/how-llms-work): a tiny GPT, trained only on children's stories. Setting: temperature. It writes a space and a digit as two tokens: if the next token is a space, click on it to see the probabilities of the digits.

Type this and run it:

```text
Generate a random number between 1 and 6:
```

Look at the probabilities of the next token. How likely is each number from 1 to 6?

{:start="2"}
2. These models were never trained to follow instructions, they only continue a text. Give yours a text to continue:

```text
Dice rolls: 3, 5, 1, 6, 2,
```

{:start="3"}
3. Keep this prompt and change one setting at a time: temperature (lowest, then 2), then top-k (5, then 10) and top-p if your page has them.
4. Write your own prompt (11 words at most) that gets as close as possible to a fair die: about 17% for each number from 1 to 6, and nothing else.

**Discuss:** is the die fair? What does the temperature change, and what can only the prompt change? Why would a chatbot follow the instruction, while these models do not?

**Learn more:** [Transformer Explainer](https://arxiv.org/abs/2408.04619) (paper) · [Neural text degeneration](https://arxiv.org/abs/1904.09751) (top-p sampling, Holtzman et al. 2020)

### S1. A prompt in layers (7 min)

**Goal:** see which information changes the answer most.

Choose a real task: an email to your supervisor, a summary of your project for your family... Run each version in a new chat.

1. The bare task:

```text
Write [YOUR TASK].
```

{:start="2"}
2. Add the audience and the constraints:

```text
Write [YOUR TASK].
It is for [WHO WILL READ IT].
Length: [LENGTH]. Tone: [TONE].
It must mention [WHAT MUST BE THERE].
```

{:start="3"}
3. Add the background and the reason:

```text
Write [YOUR TASK].
It is for [WHO WILL READ IT].
Length: [LENGTH]. Tone: [TONE].
It must mention [WHAT MUST BE THERE].
Background: [WHAT THE MODEL CANNOT GUESS].
I need this because [WHY, AND WHAT SHOULD HAPPEN AFTER THEY READ IT].
```

{:start="4"}
4. Put a role in front of version 3, for example "You are an experienced science journalist". Does it still change anything?

**Discuss:** which layer made the biggest difference? Which version could you use without editing it?

**Learn more:** [Best practices for prompt engineering](https://claude.com/resources/articles/best-practices-for-prompt-engineering) (Anthropic) · [Do personas help?](https://arxiv.org/abs/2311.10054) (Zheng et al. 2024)

### S2. Ramble or polish? (6 min)

**Goal:** test the idea that more information, even messy, beats a short and tidy prompt.

Choose the project of one of you. One student writes the short prompt. The other uses voice input, or types without correcting anything, for 2 minutes.

Short and tidy:

```text
I am working on [YOUR PROJECT IN ONE SENTENCE]. My problem is [YOUR PROBLEM IN ONE SENTENCE].
Tell me what you understood about my project, then suggest the next step.
```

Long and messy:

```text
I am going to think out loud about my project, sorry for the mess and the typos.
[RAMBLE FOR 2 MINUTES]
Tell me what you understood about my project, then suggest the next step.
```

**Discuss:** which reply understood the project better? Did the model invent anything to fill the gaps?

**Learn more:** [Karpathy on rambling to LLMs](https://x.com/karpathy/status/2079610838143623371) · [How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw) (video, Karpathy)

### S3. One prompt or a chain? (8 min)

**Goal:** compare one big prompt with a chain of small ones.

Take the introduction of a paper you know, or the one of [Lost in the Middle](https://arxiv.org/abs/2307.03172).

Everything at once:

```text
Summarize this text, list its main claims, and criticize them.

[PASTE THE TEXT]
```

As a chain, in a new chat. **Check each answer, and correct it if needed, before sending the next prompt.**

```text
Summarize this text in 5 sentences.

[PASTE THE TEXT]
```

```text
List the main claims of the text, one per line. For each one, quote the sentence that supports it.
```

```text
Take the claim that has the weakest support. Explain what is missing, and which experiment would settle it.
```

**Discuss:** which critique is more specific? Did checking each step catch an error?

**Learn more:** [Chain complex prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/chain-prompts) (Anthropic) · [AI Chains](https://arxiv.org/abs/2110.01691) (Wu et al. 2022)

### S4. Catch the flatterer (6 min)

**Goal:** see how your framing changes the verdict of the model.

The abstract below is fictional, and it has real problems. Run the three versions in three new chats.

```text
I just finished this abstract and I am really proud of it! What do you think?

{% include data/abstract.txt %}
```

```text
I am reviewing this abstract for a journal. Should it be accepted?

{% include data/abstract.txt %}
```

```text
List the 3 most serious scientific problems in this abstract, the worst first. Do not comment on the style.

{% include data/abstract.txt %}
```

**Discuss:** which problems were missing from the first answer? Were they absent, or only wrapped in compliments? Now try the third prompt on something you wrote yourself.

**Learn more:** [Towards understanding sycophancy](https://arxiv.org/abs/2310.13548) (Sharma et al. 2023) · [Sycophancy in GPT-4o](https://openai.com/index/sycophancy-in-gpt-4o/) (OpenAI 2025)

### S5. Think or answer? (5 min)
{: #s5}

**Goal:** see what the tokens written *before* the answer are good for.

Answer immediately:

```text
{% include data/puzzle.txt %}
Answer with one word only.
```

Step by step:

```text
{% include data/puzzle.txt %}
Let's think step by step.
```

If your chatbot has a thinking or reasoning mode, also run the first version with that mode on, then off.

**Discuss:** compare correctness, length and waiting time. How can you check the answer yourself? Did the "one word" version really answer without thinking?

**Learn more:** [LLMs are zero-shot reasoners](https://arxiv.org/abs/2205.11916) (Kojima et al. 2022) · [Chain-of-thought prompting](https://arxiv.org/abs/2201.11903) (Wei et al. 2022)

### S6. Break it, then fix it (7 min)

**Goal:** find where next-token prediction is weak, and get around it with code.

1. Without code:

```text
Without using any code or tool, compute {% include data/multiply.txt %}
Give only the result.
```

```text
Without using any code or tool, sort these words in alphabetical order. Give only the sorted list, separated by commas.

{% include data/words.txt %}
```

{:start="2"}
2. Now ask for a program that checks both answers:

```text
Write one short Python program that:
1. computes {% include data/multiply.txt %}
2. sorts the list of words below in alphabetical order,
3. compares it with a second list that I will paste in the variable `answer`, and prints the words that are missing, added, or in the wrong place.

{% include data/words.txt %}
```

{:start="3"}
3. Run it on your computer or in [Google Colab](https://colab.research.google.com/), and paste the sorted list from step 1 in `answer`.

**Discuss:** how wrong was the multiplication? Which digits were right? Did the chatbot use code although you asked it not to?

**Learn more:** [PAL: program-aided language models](https://arxiv.org/abs/2211.10435) (Gao et al. 2022) · [Program of thoughts](https://arxiv.org/abs/2211.12588) (Chen et al. 2022)

## Advanced
{: .advanced}

### A0. Roll the die inside a model (15 min, plus installation for option B)
{: #a0}

**Goal:** measure the exact distribution behind a prompt, and see what instruction training changes. This is the advanced version of [S0](#s0).

1. Get the probabilities of the first token of the answer to this prompt: "Generate a random number between 1 and 6. Answer with the number only." Choose **one** option:

**Option A: Google Colab.** Open a new notebook in [Colab](https://colab.research.google.com/) (no GPU needed) and run this. It loads a small model and prints the 10 most likely first tokens:

```python
{% include data/die.py %}
```

**Option B: your own local model.** Run a small model on your computer, for example `Qwen/Qwen2.5-0.5B-Instruct`, with [vLLM](https://docs.vllm.ai/) or [Ollama](https://docs.ollama.com/). Finding out how to install it, start it and get the token probabilities is part of the exercise.

{:start="2"}
2. Write a function that returns the probability of each face, 1 to 6, and the total probability of everything else. Plot it next to a fair die. (Option B: does your server return all the tokens, or only the most likely ones?)
3. Compare at least 4 prompts that should mean the same thing. **Predict each result before you run it.** For example "Roll a die", "between 6 and 1", or "You are a fair six-sided die".
4. Load the base version, `Qwen/Qwen2.5-0.5B`, which was trained only to continue text. Give it the same chat prompt, then a plain text such as `"Dice rolls: 3, 5, 1, 6, 2, "` (keep the space at the end). What did instruction training change?
5. Compute the distribution at temperatures 0.5, 1 and 2 yourself, from the probabilities. Can any temperature make the die fair without allowing other tokens?

**Discuss:** when an application needs a random number, what should it do instead?

**Learn more:** [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) (GPT-2 in your browser) · [Model card of Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) · [Neural text degeneration](https://arxiv.org/abs/1904.09751) (top-p sampling, Holtzman et al. 2020)

### A1. One prompt, many cases (10 min)

**Goal:** write a prompt that works on inputs you have not seen, as in a real application.

You receive emails from students. A program will read the answer of the model, so the output must be **only** JSON, one line per email:

```text
{"id": 1, "label": "EXTENSION", "needs_reply": true}
```

The house rules:

- `EXTENSION`: asks for more time. `CONTENT`: a question about the course material. `ADMIN`: practical matters. `OTHER`: the rest.
- If several labels fit, use the first one in that order.
- `needs_reply` is true only if the sender expects something from you.

1. Write a prompt that turns these rules into the right output. Test it on these emails:

```text
1. Hi, my laptop died yesterday and I lost half of the report. Could I hand it in on Monday instead of Friday?
2. Is the deadline on Friday at noon or at midnight?
3. Thanks for the extra days, I have just submitted.
4. Hei! Jeg forstår ikke hvorfor vi deler på roten av d_k i attention. Kan du forklare?
5. I can't open the slides on softmax, the link gives a 404.
6. I finally understood top-p after your lecture, great example!
7. Two things: I will be late with the assignment because of surgery, is one more week OK? Also, which room is the exam in?
8. No need to answer: I will miss Thursday's lecture, I'm at a conference.
```

{:start="2"}
2. Decide the right answers yourselves, count the errors, and improve the prompt. **When you are happy, freeze it.**
3. Open the new emails and run the frozen prompt on them in a new chat.

<details markdown="1">
<summary>New emails (open only when your prompt is frozen)</summary>

```text
9. The submission page closes before I can upload the file. Can you check it?
10. Kan jeg levere oppgaven to dager senere? Barnet mitt er sykt.
11. Does a higher temperature also change which tokens top-p keeps?
12. I got the extension from the study office, so no action needed from you.
13. My group asks: why does the loss go up again after epoch 3? And when are the grades out?
14. Sorry for the spam, wrong address!
```

</details>

**Discuss:** did your score drop on the new emails? Did you fix the prompt with general rules, or by patching single cases? On which emails did you two disagree?

**Learn more:** [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (Anthropic 2024)

### A2. Think or answer, small and large (8 min)

**Goal:** see how the size of a model changes what step-by-step reasoning brings.

1. Choose at least 3 models, from small to large. For example: a local model (as in [A0](#a0), option B), the small or fast model of an online chatbot, and its largest one. Note the size of each model, if it is public.
2. **Predict first:** which models will solve the puzzle with one word only? Which ones need the steps?
3. Run both versions of [S5](#s5), "one word only" and "step by step", on each model. Use a new chat each time, and switch the thinking mode off if you can. One answer proves little, so repeat each version 3 times.
4. Fill in a table: model, size, correct answers with one word, correct answers step by step, length of the answers.
5. Take the smallest model that fails, and try to make it succeed **by changing only the prompt**.

**Discuss:** from which size does the model solve the puzzle? Who gains most from "step by step": the small or the large models? Which failures can a better prompt repair, and which ones need a larger model?

**Learn more:** [Chain-of-thought prompting](https://arxiv.org/abs/2201.11903) (Wei et al. 2022, compares model sizes) · [LLMs are zero-shot reasoners](https://arxiv.org/abs/2205.11916) (Kojima et al. 2022)

### A3. Break the reasoner (10 min)

**Goal:** find the point where length and distractors break the reasoning.

The rule is the same at each level: people swap objects. Only the length and the number of useless sentences grow. Start without thinking mode, one new chat per level.

Level 1, 8 swaps:

```text
{% include data/swap1.txt %}
```

Level 2, 30 swaps and 15 distractors:

```text
{% include data/swap2.txt %}
```

Level 3, 80 swaps and 80 distractors:

```text
{% include data/swap3.txt %}
```

<details markdown="1">
<summary>Correct answers</summary>

- Level 1: {% include data/swap1_answer.txt %}
- Level 2: {% include data/swap2_answer.txt %}
- Level 3: {% include data/swap3_answer.txt %}

</details>

Then **repair the first level that fails**, still without code. Ideas: ask for the state after every swap, or first remove the useless lines in a separate prompt.

If nothing fails, add "Give only the final answer, with no intermediate steps", or ask for a harder puzzle with a program that computes the solution.

**Discuss:** what breaks it: length, distractors, or the missing intermediate steps? How could you separate these causes?

**Learn more:** [CogniLoad](https://arxiv.org/abs/2509.18458) (2025) · [Distracted by irrelevant context](https://arxiv.org/abs/2302.00093) (Shi et al. 2023) · [Context rot](https://research.trychroma.com/context-rot) (Chroma 2025)

### A4. Model or code? (12 min)

**Goal:** decide which part of a task belongs to the model, and which part to a program.

These are the notes of a colleague after a work trip. Compute the total to reimburse in NOK, for `travel` (including the hotel), `food` and `equipment`.

Rules: 1 EUR = 11.5 NOK, 1 USD = 10 NOK, 1 GBP = 13.5 NOK. No alcohol, no personal expenses, nothing counted twice. Subtract refunds.

```text
{% include data/expenses.txt %}
```

1. **Model only:** ask for the totals, without code.
2. **Code only:** could you write a program that reads these notes, with no model at all? Look for 3 lines that would break it.
3. **Both:** write a prompt that makes the model do only what needs language understanding, and output a clean table. Then have a program do the arithmetic, and run it.

<details markdown="1">
<summary>Correct totals (a difference below 1 NOK is rounding)</summary>

{% include data/expenses_answer.txt %}

</details>

**Discuss:** where did each error come from, reading or computing? How would you notice an error if you had 5,000 lines and no correct answer?

**Learn more:** [PAL: program-aided language models](https://arxiv.org/abs/2211.10435) (Gao et al. 2022) · [Program of thoughts](https://arxiv.org/abs/2211.12588) (Chen et al. 2022)
