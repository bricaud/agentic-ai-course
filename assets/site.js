// Adds a Copy button to every code block and highlights [PARTS TO FILL IN].
document.querySelectorAll("main pre").forEach((pre) => {
  const text = pre.textContent.trimEnd();

  const box = document.createElement("div");
  box.className = "prompt";
  pre.replaceWith(box);

  const button = document.createElement("button");
  button.type = "button";
  button.className = "copy";
  button.textContent = "Copy";
  button.setAttribute("aria-live", "polite");
  box.append(button, pre);

  const code = pre.querySelector("code") || pre;
  code.textContent = "";
  text.split(/(\[[A-Z][A-Z ,'\/0-9-]+\])/).forEach((part, i) => {
    if (i % 2) {
      const mark = document.createElement("mark");
      mark.textContent = part;
      code.append(mark);
    } else code.append(part);
  });

  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(text);
      button.textContent = "Copied";
    } catch {
      getSelection().selectAllChildren(code);
      button.textContent = "Press Ctrl+C";
    }
    setTimeout(() => (button.textContent = "Copy"), 1800);
  });
});
