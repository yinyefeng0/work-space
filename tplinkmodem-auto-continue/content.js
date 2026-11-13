(() => {
  "use strict";
  if (location.hostname !== "tplinkmodem.net" || window.top !== window) return;
  // Allow reinjection after installation without creating duplicate observers.
  if (globalThis.__tplinkAutoContinue) return;
  globalThis.__tplinkAutoContinue = true;

  let timer, observer, deadline, running = false;
  let continueClicks = 0, nextContinueAt = 0, confirmed = false, allowed = true;

  function visible(element) {
    return !!element && element.getClientRects().length > 0 &&
      getComputedStyle(element).visibility !== "hidden" &&
      !element.closest('[aria-hidden="true"], [hidden]');
  }

  function report(status) {
    chrome.runtime.sendMessage({ type: "PAGE_STATUS", status }).catch(() => {});
  }

  function stop() {
    running = false;
    clearInterval(timer);
    observer?.disconnect();
  }

  function step() {
    if (!running) return;
    if (Date.now() > deadline) {
      stop();
      report("timeout");
      return;
    }
    if ([...document.querySelectorAll('input[type="password"]')].some(visible)) {
      stop();
      report("login");
      return;
    }
    // These identifiers come from the supplied Welcome.html and are language independent.
    const entry = document.getElementById("click-continue");
    if (document.documentElement.id !== "welcome-html" || !entry ||
        !document.getElementById("welcome-modal")) return;

    const modal = document.getElementById("welcome-modal-container");
    if (visible(modal)) {
      const buttons = [...modal.querySelectorAll(".msg-btn-container button")];
      // TP-Link generates random button IDs. Its confirm button is last in this modal.
      const ok = buttons[buttons.length - 1];
      if (!confirmed && visible(ok) && !ok.disabled && ok.getAttribute("aria-disabled") !== "true") {
        confirmed = true;
        stop(); // Never submit /cgi/welcome twice, even while waiting for the response.
        if (!allowed) return;
        report("confirmed");
        ok.click();
      }
      return;
    }
    if (visible(entry) && entry.getAttribute("aria-disabled") !== "true" &&
        continueClicks < 3 && Date.now() >= nextContinueAt) {
      continueClicks++;
      nextContinueAt = Date.now() + 2000;
      report("welcome");
      entry.click(); // Bubbles to div.click-container, which owns the router's handler.
    }
  }

  function start() {
    if (running || confirmed) return;
    running = true;
    deadline = Date.now() + 45000;
    continueClicks = 0;
    nextContinueAt = 0;
    timer = setInterval(step, 400);
    observer = new MutationObserver(() => step());
    observer.observe(document.documentElement, {
      childList: true, subtree: true, attributes: true,
      attributeFilter: ["class", "style", "hidden", "aria-hidden", "aria-disabled"]
    });
    step();
  }

  chrome.storage.local.get({ enabled: true }).then(({ enabled }) => {
    allowed = enabled;
    if (enabled) start();
  });
  chrome.storage.onChanged.addListener((changes, area) => {
    if (area !== "local" || !changes.enabled) return;
    allowed = changes.enabled.newValue;
    if (changes.enabled.newValue) start();
    else stop();
  });
})();
