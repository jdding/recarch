const copyButton = document.querySelector("[data-copy-prompt]");
const promptText = document.getElementById("ai-prompt");
const copyStatus = document.getElementById("ai-copy-status");

copyButton.hidden = false;
copyButton.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(promptText.textContent);
    copyStatus.textContent = copyButton.dataset.copied;
  } catch {
    const selection = window.getSelection();
    const range = document.createRange();
    range.selectNodeContents(promptText);
    selection.removeAllRanges();
    selection.addRange(range);
    copyStatus.textContent = copyButton.dataset.copyFailed;
  }
});
