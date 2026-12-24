// Counts taps on buy buttons. The link opens as normal; a hidden frame loads /go/<key>/, which Cloudflare Web Analytics counts as a page view.
document.addEventListener("click", e => {
  const a = e.target.closest("a[data-go]");
  if (!a) return;
  const f = document.createElement("iframe");
  f.src = "/go/" + a.dataset.go + "/";
  f.style.cssText = "position:absolute;width:1px;height:1px;border:0;opacity:0;pointer-events:none";
  f.setAttribute("aria-hidden", "true"); f.tabIndex = -1;
  document.body.append(f);
  setTimeout(() => f.remove(), 15000);
}, true);
