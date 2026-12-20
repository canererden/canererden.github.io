document.addEventListener("DOMContentLoaded", () => {
  const isEnglish = document.documentElement.lang === "en";
  const copiedMessage = isEnglish ? "Copied" : "Kopyalandı";
  const failedMessage = isEnglish ? "Copy failed. Select and copy the citation manually." : "Kopyalanamadı. Atıf bilgisini seçip elle kopyalayın.";
  const status = document.querySelector(".publication-copy-status");

  async function copyText(text) {
    try {
      await navigator.clipboard.writeText(text);
      return;
    } catch (_) {
      const textarea = document.createElement("textarea");
      textarea.value = text;
      textarea.style.position = "fixed";
      textarea.style.opacity = "0";
      document.body.appendChild(textarea);
      textarea.select();
      const copied = document.execCommand("copy");
      textarea.remove();
      if (!copied) throw new Error(failedMessage);
    }
  }

  document.querySelectorAll(".copy-publication-citation").forEach((button) => {
    button.addEventListener("click", async () => {
      const citation = button.closest("[data-publication-citation]")?.querySelector(".publication-citation__text");
      if (!citation) {
        status.textContent = failedMessage;
        return;
      }

      const originalHtml = button.innerHTML;
      try {
        await copyText(citation.innerText.trim());
        status.textContent = copiedMessage;
        button.textContent = copiedMessage;
        window.setTimeout(() => {
          button.innerHTML = originalHtml;
        }, 1600);
      } catch (_) {
        status.textContent = failedMessage;
      }
    });
  });
});
