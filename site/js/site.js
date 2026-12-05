// AirKey Vision documentation controls by Brajesh.
const code = document.querySelector("#setup-code");
const button = document.querySelector("#copy-setup");
const status = document.querySelector("#copy-status");

if (navigator.clipboard && code && button && status) {
  button.hidden = false;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = "Setup commands copied.";
    } catch {
      status.textContent = "Copy failed. Select the setup commands to copy them manually.";
    }
  });
}
