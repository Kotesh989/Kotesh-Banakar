"""Styling constants for the digital twin Gradio app."""

GOLD = "#ecad0a"
BLUE = "#209dd7"
PURPLE = "#753991"

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

CSS = """
/* ============================================================
   DIGITAL TWIN — PREMIUM AI CHAT / GLASSMORPHISM
   ============================================================ */

:root {
  --bg: #070a12;
  --bg-2: #101328;

  --text: #f5f7ff;
  --muted: #9da5b8;

  --blue: #4ea8ff;
  --purple: #8f5cff;
  --purple-2: #6e42ff;
  --gold: #f3b72c;

  --glass: rgba(255,255,255,.055);
  --glass-2: rgba(255,255,255,.085);
  --glass-border: rgba(255,255,255,.14);

  --shadow: rgba(0,0,0,.38);
}

/* ============================================================
   BACKGROUND
   ============================================================ */

html,
body,
gradio-app {
  width: 100% !important;
  height: 100% !important;
  min-height: 100% !important;

  background:
    radial-gradient(
      650px 500px at 86% 4%,
      rgba(103,72,255,.20),
      transparent 72%
    ),
    radial-gradient(
      650px 520px at 0% 45%,
      rgba(31,143,255,.13),
      transparent 72%
    ),
    radial-gradient(
      700px 500px at 18% 100%,
      rgba(103,52,190,.18),
      transparent 72%
    ),
    linear-gradient(
      135deg,
      var(--bg),
      var(--bg-2)
    ) !important;

  color: var(--text) !important;
}

body {
  overflow-x: hidden !important;
  overflow-y: hidden !important;
}

footer,
.built-with,
.show-api,
.api-docs {
  display: none !important;
}

/* ============================================================
   APP WIDTH
   ============================================================ */

.gradio-container {
  width: calc(100vw - 96px) !important;
  max-width: 1450px !important;
  min-width: 0 !important;
  height: 100vh !important;
  height: 100dvh !important;
  min-height: 100vh !important;
  min-height: 100dvh !important;

  margin: 0 auto !important;
  padding: 30px 0 28px !important;

  background: transparent !important;

  color: var(--text) !important;

  font-family:
    Inter,
    -apple-system,
    BlinkMacSystemFont,
    "Segoe UI",
    sans-serif !important;

  display: flex !important;
  flex-direction: column !important;
  overflow: hidden !important;
}

.gradio-container .main,
.gradio-container .contain,
.gradio-container .wrap {
  width: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
  margin: 0 !important;
  padding: 0 !important;

  display: flex !important;
  flex-direction: column !important;
  flex: 1 1 auto !important;
  min-height: 0 !important;
  overflow: hidden !important;
}

.gradio-container * {
  min-width: 0;
}

/* ============================================================
   HEADER
   ============================================================ */

.gradio-container h1 {
  position: relative !important;

  margin: 0 0 8px !important;
  padding: 0 !important;

  border: 0 !important;

  color: var(--text) !important;

  font-size: 42px !important;
  line-height: 1.05 !important;

  font-weight: 800 !important;

  letter-spacing: -.045em !important;

  text-align: left !important;

  text-shadow:
    0 5px 30px rgba(91,79,255,.20);
}

/* Sparkle before title */
.gradio-container h1::before {
  content: "✦";

  display: inline-block;

  margin-right: 14px;

  color: var(--gold);

  font-size: .68em;

  vertical-align: .16em;

  text-shadow:
    0 0 14px rgba(243,183,44,.55);
}

/* Gradient underline */
.gradio-container h1::after {
  content: "";

  display: block;

  width: 240px;
  height: 4px;

  margin-top: 16px;

  border-radius: 999px;

  background:
    linear-gradient(
      90deg,
      var(--gold) 0%,
      var(--purple) 55%,
      var(--blue) 100%
    ) !important;

  box-shadow:
    0 0 18px rgba(111,91,255,.40);
}

.gradio-container h1 + p {
  margin: 13px 0 22px !important;

  color: var(--text) !important;

  font-size: 17px !important;
  line-height: 1.4 !important;
}

/* ============================================================
   REMOVE DEFAULT GRADIO SURFACES
   ============================================================ */

.block,
.form {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* ============================================================
   CHAT WINDOW
   ============================================================ */

.chatbot,
.chatbot.block {
  width: 100% !important;

  flex: 1 1 auto !important;

  height: auto !important;
  min-height: 0 !important;
  max-height: none !important;

  margin: 0 !important;

  padding: 28px 30px 34px !important;

  background:
    rgba(255,255,255,.012) !important;

  border:
    1px solid rgba(255,255,255,.07) !important;

  border-radius:
    30px !important;

  overflow-y:
    auto !important;

  overflow-x:
    hidden !important;

  backdrop-filter:
    blur(28px) saturate(135%) !important;

  -webkit-backdrop-filter:
    blur(28px) saturate(135%) !important;

  box-shadow:
    0 32px 100px rgba(0,0,0,.30),
    inset 0 1px 0 rgba(255,255,255,.04) !important;
}

.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label,
.chatbot > .label-container {
  display: none !important;
}

/* ============================================================
   MESSAGE ROW
   ============================================================ */

.message-row {
  width: 100% !important;

  margin: 0 !important;
  padding: 14px 0 !important;

  background: transparent !important;

  border: 0 !important;

  box-shadow: none !important;
}

.message-row > div,
.message-row .role,
.message-wrap,
.bubble-wrap {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* ============================================================
   USER MESSAGE
   ONE VISIBLE GLASS BUBBLE
   ============================================================ */

/* All outer Gradio wrappers are invisible */
.message-row.user-row,
.message-row[data-role="user"],
.message-row.user-row > div,
.message-row[data-role="user"] > div,
.message-row.user-row > div > div,
.message-row[data-role="user"] > div > div,
.message-row.user-row .message-wrap,
.message-row[data-role="user"] .message-wrap,
.message-row.user-row .bubble-wrap,
.message-row[data-role="user"] .bubble-wrap {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* Push question to the right */
.message-row.user-row,
.message-row[data-role="user"] {
  display: flex !important;

  justify-content: flex-end !important;
  align-items: flex-start !important;
}

.message-row.user-row > div,
.message-row[data-role="user"] > div {
  width: auto !important;

  max-width: 460px !important;

  flex: 0 0 auto !important;

  padding: 0 !important;
}

/* Hide duplicate Gradio bubble surfaces */
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message-bubble,
.message-row[data-role="user"] .bubble {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  padding: 0 !important;
}

/* ONLY visible user glass */
.message-row.user-row .message,
.message-row[data-role="user"] .message {
  position: relative !important;

  display: block !important;

  width: auto !important;
  max-width: 100% !important;

  margin: 0 !important;

  padding: 20px 24px 18px !important;

  background:
    linear-gradient(
      135deg,
      rgba(45,125,255,.17),
      rgba(109,69,255,.14) 55%,
      rgba(180,92,157,.10)
    ) !important;

  border:
    1px solid rgba(103,151,255,.30) !important;

  border-radius:
    24px !important;

  color:
    var(--text) !important;

  backdrop-filter:
    blur(28px) saturate(150%) !important;

  -webkit-backdrop-filter:
    blur(28px) saturate(150%) !important;

  box-shadow:
    0 20px 50px rgba(0,0,0,.24),
    inset 0 1px 0 rgba(255,255,255,.10),
    inset -1px -1px 0 rgba(145,84,255,.20) !important;
}

/* Small blue/purple glow on the right edge */
.message-row.user-row .message::after,
.message-row[data-role="user"] .message::after {
  content: "";

  position: absolute;

  right: -1px;
  top: 14px;
  bottom: 14px;

  width: 2px;

  border-radius: 99px;

  background:
    linear-gradient(
      180deg,
      var(--blue),
      var(--purple)
    );

  box-shadow:
    0 0 12px rgba(120,91,255,.65);
}

/* Keep inner content transparent */
.message-row.user-row .message > *,
.message-row[data-role="user"] .message > * {
  background: transparent !important;

  border-color: transparent !important;

  box-shadow: none !important;
}

.message-row.user-row .message p,
.message-row[data-role="user"] .message p {
  margin: 0 !important;

  color: var(--text) !important;

  font-size: 17px !important;

  line-height: 1.55 !important;
}

/* ============================================================
   ASSISTANT MESSAGE
   ============================================================ */

.message-row.bot-row,
.message-row[data-role="assistant"] {
  display: flex !important;

  justify-content: flex-start !important;

  width: 100% !important;
}

.message-row.bot-row > div,
.message-row[data-role="assistant"] > div {
  width: 100% !important;

  max-width: 100% !important;
}

/* Avatar-like decoration */
.message-row.bot-row::before,
.message-row[data-role="assistant"]::before {
  content: "✦";

  flex: 0 0 64px;

  width: 64px;
  height: 64px;

  margin:
    2px 20px 0 0;

  display: flex;

  align-items: center;
  justify-content: center;

  border-radius: 50%;

  color: #ffffff;

  font-size: 28px;

  background:
    radial-gradient(
      circle at 35% 30%,
      #b58cff,
      #6453ff 48%,
      #24256e 100%
    );

  border:
    1px solid rgba(255,255,255,.16);

  box-shadow:
    0 0 25px rgba(92,80,255,.55),
    inset 0 1px 0 rgba(255,255,255,.20);
}

/* Assistant glass card */
.message-row.bot-row .message,
.message-row[data-role="assistant"] .message {
  position: relative !important;

  width: 100% !important;
  max-width: 100% !important;

  margin: 0 !important;

  padding: 27px 30px 24px !important;

  background:
    linear-gradient(
      145deg,
      rgba(255,255,255,.085),
      rgba(255,255,255,.030)
    ) !important;

  border:
    1px solid rgba(82,153,255,.24) !important;

  border-radius:
    25px !important;

  color:
    var(--text) !important;

  backdrop-filter:
    blur(27px) saturate(135%) !important;

  -webkit-backdrop-filter:
    blur(27px) saturate(135%) !important;

  box-shadow:
    0 22px 55px rgba(0,0,0,.24),
    inset 0 1px 0 rgba(255,255,255,.065),
    inset 0 -1px 0 rgba(117,70,255,.18) !important;
}

.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message-bubble,
.message-row[data-role="assistant"] .bubble {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  padding: 0 !important;
}

/* ============================================================
   ASSISTANT CONTENT
   ============================================================ */

.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  color: var(--text) !important;

  font-size: 16px !important;

  line-height: 1.72 !important;
}

.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
  color: inherit !important;

  font-size: 16px !important;

  line-height: 1.72 !important;

  margin: 0 0 15px !important;
}

.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child {
  margin-bottom: 0 !important;
}

/* Headings */
.message-row h1,
.message-row h2,
.message-row h3,
.message-row h4 {
  color: var(--text) !important;

  font-weight: 750 !important;

  letter-spacing: -.025em !important;

  margin: 24px 0 11px !important;
}

.message-row h1 { font-size: 28px !important; }
.message-row h2 { font-size: 23px !important; }
.message-row h3 { font-size: 19px !important; }
.message-row h4 { font-size: 17px !important; }

/* Lists */
.message-row ul,
.message-row ol {
  margin: 10px 0 18px !important;
  padding-left: 27px !important;
}

.message-row li {
  margin-bottom: 7px !important;
  line-height: 1.68 !important;
}

/* ============================================================
   INPUT BAR
   ============================================================ */

.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] {
  width: 100% !important;

  display: flex !important;

  align-items: center !important;

  gap: 10px !important;

  margin: 18px 0 0 !important;

  padding:
    9px 9px 9px 12px !important;

  background:
    linear-gradient(
      135deg,
      rgba(78,83,170,.16),
      rgba(255,255,255,.055)
    ) !important;

  border:
    1px solid rgba(107,119,255,.24) !important;

  border-radius:
    25px !important;

  backdrop-filter:
    blur(30px) saturate(145%) !important;

  -webkit-backdrop-filter:
    blur(30px) saturate(145%) !important;

  box-shadow:
    0 20px 60px rgba(0,0,0,.30),
    inset 0 1px 0 rgba(255,255,255,.08) !important;
}

/* Plus-style left area when Gradio exposes a button */
.input-row button:first-child,
.gr-input-row button:first-child,
.chat-input-row button:first-child {
  flex: 0 0 50px !important;

  width: 50px !important;
  min-width: 50px !important;

  height: 50px !important;
  min-height: 50px !important;

  border-radius: 50% !important;

  background:
    rgba(255,255,255,.045) !important;

  border:
    1px solid rgba(255,255,255,.08) !important;

  color:
    var(--text) !important;

  font-size:
    24px !important;
}

/* Input */
textarea,
input[type="text"] {
  flex: 1 1 auto !important;

  background: transparent !important;

  border: 0 !important;

  outline: 0 !important;

  box-shadow: none !important;

  color: var(--text) !important;

  font-family:
    Inter,
    -apple-system,
    BlinkMacSystemFont,
    "Segoe UI",
    sans-serif !important;

  font-size:
    17px !important;

  min-height:
    48px !important;

  padding:
    10px 8px !important;
}

textarea::placeholder,
input::placeholder {
  color: var(--muted) !important;
}

/* ============================================================
   SEND BUTTON
   ============================================================ */

button.submit,
button.submit-button,
.submit-button,
button[variant="primary"] {
  flex: 0 0 52px !important;

  width: 52px !important;
  min-width: 52px !important;

  height: 52px !important;
  min-height: 52px !important;

  padding: 0 !important;

  border:
    1px solid rgba(255,255,255,.22) !important;

  border-radius:
    50% !important;

  background:
    linear-gradient(
      135deg,
      #a15fff,
      #4b78ff
    ) !important;

  color:
    white !important;

  box-shadow:
    0 0 22px rgba(102,82,255,.50),
    0 9px 28px rgba(0,0,0,.25) !important;

  transition:
    transform .16s ease,
    box-shadow .16s ease !important;
}

button.submit:hover,
button.submit-button:hover,
.submit-button:hover,
button[variant="primary"]:hover {
  transform:
    scale(1.06) !important;

  box-shadow:
    0 0 30px rgba(102,82,255,.68),
    0 11px 32px rgba(0,0,0,.28) !important;
}

button.submit:active,
button.submit-button:active,
.submit-button:active {
  transform:
    scale(.96) !important;
}

button.submit svg,
button.submit-button svg,
.submit-button svg,
button[variant="primary"] svg {
  width: 21px !important;
  height: 21px !important;

  margin: auto !important;

  color: white !important;

  fill: currentColor !important;
  stroke: currentColor !important;
}

/* ============================================================
   EXAMPLES
   ============================================================ */

.examples,
.examples-holder,
[data-testid="examples"] {
  background: transparent !important;

  margin: 12px 0 0 !important;
  padding: 0 !important;
}

.examples table,
.examples-table {
  background: transparent !important;
  border: 0 !important;
}

.examples button,
.example,
.examples td button,
[data-testid="examples"] button {
  background:
    rgba(255,255,255,.045) !important;

  color:
    var(--muted) !important;

  border:
    1px solid rgba(255,255,255,.08) !important;

  border-radius:
    13px !important;

  padding:
    9px 12px !important;

  min-height:
    0 !important;

  font-size:
    12px !important;

  text-transform:
    none !important;

  letter-spacing:
    0 !important;

  backdrop-filter:
    blur(15px) !important;

  -webkit-backdrop-filter:
    blur(15px) !important;
}

.examples button:hover,
.example:hover,
[data-testid="examples"] button:hover {
  color: var(--text) !important;
  background: rgba(255,255,255,.09) !important;
}

/* ============================================================
   CHAT ACTION BUTTONS
   ============================================================ */

.icon-button,
.chatbot .icon-button {
  background:
    rgba(255,255,255,.065) !important;

  border:
    1px solid rgba(255,255,255,.10) !important;

  color:
    var(--muted) !important;

  border-radius:
    12px !important;

  box-shadow:
    none !important;

  backdrop-filter:
    blur(15px) !important;
}

.icon-button:hover,
.chatbot .icon-button:hover {
  color:
    var(--text) !important;

  background:
    rgba(255,255,255,.12) !important;
}

/* ============================================================
   CODE
   ============================================================ */

.message-row pre {
  background:
    rgba(0,0,0,.40) !important;

  border:
    1px solid rgba(255,255,255,.09) !important;

  border-radius:
    14px !important;

  padding:
    16px !important;

  margin:
    18px 0 !important;

  overflow-x:
    auto !important;
}

.message-row pre code {
  background:
    transparent !important;

  color:
    #edf0f8 !important;

  font-family:
    "JetBrains Mono",
    "Fira Code",
    Consolas,
    monospace !important;

  font-size:
    13px !important;
}

/* ============================================================
   SCROLLBAR
   ============================================================ */

::-webkit-scrollbar {
  width: 7px;
  height: 7px;
}

::-webkit-scrollbar-track {
  background: transparent;
}

::-webkit-scrollbar-thumb {
  background: rgba(255,255,255,.12);
  border-radius: 99px;
}

::-webkit-scrollbar-thumb:hover {
  background: rgba(255,255,255,.22);
}

/* ============================================================
   MOBILE
   ============================================================ */

@media (max-width: 700px) {

  .gradio-container {
    width: calc(100vw - 28px) !important;
    padding: 22px 0 24px !important;
    height: 100vh !important;
    height: 100dvh !important;
    min-height: 100vh !important;
    min-height: 100dvh !important;
  }

  .gradio-container h1 {
    font-size: 29px !important;
  }

  .gradio-container h1::after {
    width: 170px;
  }

  .chatbot,
  .chatbot.block {
    min-height: 0 !important;
    max-height: none !important;

    padding: 14px !important;

    border-radius: 21px !important;
  }

  .message-row.user-row > div,
  .message-row[data-role="user"] > div {
    max-width: 88% !important;
  }

  .message-row.bot-row::before,
  .message-row[data-role="assistant"]::before {
    flex-basis: 44px;
    width: 44px;
    height: 44px;

    margin-right: 10px;

    font-size: 20px;
  }

  .message-row.bot-row .message,
  .message-row[data-role="assistant"] .message {
    padding: 17px !important;
  }

  .input-row,
  .gr-input-row,
  .chat-input-row,
  form[class*="input"] {
    border-radius: 20px !important;
  }
}

/* ============================================================
   IMPORTANT GRADIO FIX
   Gradio creates several nested message wrappers after the
   first prompt is submitted. The previous CSS styled every
   ".message" element, which produced 2–3 glass layers.

   These rules style ONLY the outermost message surface.
   ============================================================ */

/* -------- USER: remove all nested surfaces -------- */

.message-row.user-row .message,
.message-row[data-role="user"] .message {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* -------- ASSISTANT: remove all nested surfaces -------- */

.message-row.bot-row .message,
.message-row[data-role="assistant"] .message {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* Remove Gradio's internal message background surfaces */
.message-row.user-row .message .message-bubble,
.message-row.user-row .message .bubble,
.message-row.bot-row .message .message-bubble,
.message-row.bot-row .message .bubble {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* Do not let generic .message styling create another card */
.message-row.user-row .message .message,
.message-row.bot-row .message .message,
.message-row[data-role="user"] .message .message,
.message-row[data-role="assistant"] .message .message {
  width: auto !important;
  max-width: 100% !important;

  margin: 0 !important;
  padding: 0 !important;

  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;

  border-radius: 0 !important;

  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
}

.message-row.user-row .message .message::after,
.message-row[data-role="user"] .message .message::after {
  content: none !important;
  display: none !important;
}

/* Keep markdown content transparent */
.message-row.user-row .message .prose,
.message-row.bot-row .message .prose {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* ============================================================
   RESPONSE CONTENT — clean, like the reference
   ============================================================ */

.message-row.bot-row .message p,
.message-row[data-role="assistant"] .message p {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

.message-row.bot-row .message ul,
.message-row.bot-row .message ol,
.message-row[data-role="assistant"] .message ul,
.message-row[data-role="assistant"] .message ol {
  background: transparent !important;
}

/* Use the row wrapper as the single visible surface. This avoids
   Gradio's nested .message elements stacking glass cards. */
.message-row.bot-row > div,
.message-row[data-role="assistant"] > div {
  position: relative !important;

  width: 100% !important;
  max-width: 100% !important;

  padding: 27px 30px 24px !important;

  background:
    linear-gradient(
      145deg,
      rgba(255,255,255,.085),
      rgba(255,255,255,.030)
    ) !important;

  border:
    1px solid rgba(82,153,255,.24) !important;

  border-radius:
    25px !important;

  box-shadow:
    0 22px 55px rgba(0,0,0,.24),
    inset 0 1px 0 rgba(255,255,255,.065),
    inset 0 -1px 0 rgba(117,70,255,.18) !important;
}

.message-row.user-row > div,
.message-row[data-role="user"] > div {
  position: relative !important;

  padding: 20px 24px 18px !important;

  background:
    linear-gradient(
      135deg,
      rgba(45,125,255,.17),
      rgba(109,69,255,.14) 55%,
      rgba(180,92,157,.10)
    ) !important;

  border:
    1px solid rgba(103,151,255,.30) !important;

  border-radius:
    24px !important;

  box-shadow:
    0 20px 50px rgba(0,0,0,.24),
    inset 0 1px 0 rgba(255,255,255,.10),
    inset -1px -1px 0 rgba(145,84,255,.20) !important;
}

.message-row.user-row > div::after,
.message-row[data-role="user"] > div::after {
  content: "";

  position: absolute;

  right: -1px;
  top: 14px;
  bottom: 14px;

  width: 2px;

  border-radius: 99px;

  background:
    linear-gradient(
      180deg,
      var(--blue),
      var(--purple)
    );

  box-shadow:
    0 0 12px rgba(120,91,255,.65);
}

.message-row .message,
.message-row .message-bubble,
.message-row .bubble,
.message-row .prose,
.message-row .md {
  width: auto !important;
  max-width: 100% !important;

  margin: 0 !important;
  padding: 0 !important;

  background: transparent !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;

  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
}

.message-row .message::after {
  content: none !important;
  display: none !important;
}

/* Final high-specificity flattening. These override the earlier
   user/assistant glass rules so nested Gradio messages stay flat. */
.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row.user-row .prose,
.message-row.user-row .md,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble,
.message-row[data-role="user"] .bubble,
.message-row[data-role="user"] .prose,
.message-row[data-role="user"] .md,
.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row.bot-row .prose,
.message-row.bot-row .md,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble,
.message-row[data-role="assistant"] .bubble,
.message-row[data-role="assistant"] .prose,
.message-row[data-role="assistant"] .md {
  position: static !important;

  width: auto !important;
  max-width: 100% !important;

  margin: 0 !important;
  padding: 0 !important;

  background: transparent !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;

  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
}

.message-row.user-row .message::after,
.message-row[data-role="user"] .message::after {
  content: none !important;
  display: none !important;
}

/* Keep only one input glass surface. Gradio may nest an input row
   inside a form, or a form inside an input row, depending on version. */
.input-row form[class*="input"],
.gr-input-row form[class*="input"],
.chat-input-row form[class*="input"],
form[class*="input"] .input-row,
form[class*="input"] .gr-input-row,
form[class*="input"] .chat-input-row,
.input-row .form,
.gr-input-row .form,
.chat-input-row .form,
form[class*="input"] .form {
  margin: 0 !important;
  padding: 0 !important;

  background: transparent !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;

  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
}

/* Full-screen chat fallback for older Gradio layouts. Some versions
   do not let the Chatbot participate in the container flex height. */
#twin-chatbot,
#twin-chatbot.chatbot,
#twin-chatbot.block {
  flex: 1 1 auto !important;

  height: calc(100vh - 280px) !important;
  height: calc(100dvh - 280px) !important;

  min-height: 560px !important;
  max-height: none !important;

  overflow-y: auto !important;
  overflow-x: hidden !important;
}

#twin-chatbot > div,
#twin-chatbot .wrap,
#twin-chatbot .messages,
#twin-chatbot [class*="scroll"],
#twin-chatbot [class*="container"] {
  height: 100% !important;
  max-height: none !important;
}

.chatbot,
.chatbot.block {
  height: calc(100vh - 360px) !important;
  height: calc(100dvh - 360px) !important;

  min-height: calc(100vh - 360px) !important;
  min-height: calc(100dvh - 360px) !important;

  max-height: none !important;
}

.chatbot > div,
.chatbot .wrap,
.chatbot .messages,
.chatbot [class*="message"] {
  max-height: none !important;
}

@media (max-width: 700px) {
  #twin-chatbot,
  #twin-chatbot.chatbot,
  #twin-chatbot.block {
    height: calc(100vh - 240px) !important;
    height: calc(100dvh - 240px) !important;

    min-height: 420px !important;
  }

  .chatbot,
  .chatbot.block {
    height: calc(100vh - 300px) !important;
    height: calc(100dvh - 300px) !important;

    min-height: calc(100vh - 300px) !important;
    min-height: calc(100dvh - 300px) !important;
  }
}

"""





JS = """
() => {
  document.title = 'Digital Twin';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""
