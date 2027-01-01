/* ==========================================================
   Jarvis Voice Assistant — Continuous Wake-Word UI (app.js)
   Mirrors your VS Code main.py behavior:
     1. Stays continuously in STANDBY listening ONLY for "Jarvis"
        (ignores all other speech / background chatter)
     2. When you say "Jarvis" -> replies "Yes Sir." and listens
        for your command (or runs trailing words in the same breath,
        e.g. "Jarvis open YouTube")
     3. Executes through app.py -> main.py -> speaks reply
     4. Automatically returns to STANDBY so you never need to tap again!
   ========================================================== */

const body = document.body;
const micOrb = document.getElementById("micOrb");
const stateBadge = document.getElementById("stateBadge");
const orbHint = document.getElementById("orbHint");
const heardText = document.getElementById("heardText");
const replyText = document.getElementById("replyText");
const historyList = document.getElementById("historyList");
const connectionStatus = document.getElementById("connectionStatus");
const siteCountPill = document.getElementById("siteCountPill");

const micEngineBtn = document.getElementById("micEngineBtn");
const micEngineLabel = document.getElementById("micEngineLabel");
const wakeWordBtn = document.getElementById("wakeWordBtn");
const wakeWordLabel = document.getElementById("wakeWordLabel");
const voiceSelect = document.getElementById("voiceSelect");
const ttsBtn = document.getElementById("ttsBtn");
const ttsLabel = document.getElementById("ttsLabel");
const clearLogBtn = document.getElementById("clearLogBtn");

const textForm = document.getElementById("textForm");
const textInput = document.getElementById("textInput");

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const WAKE_REGEX = /\b(?:hey\s+)?(?:jarvis|jarves|jarvish)\b[,\s]*(.*)/i;

const state = {
  mode: "idle", // idle | standby | listening | processing | speaking | error
  micEngine: SpeechRecognition ? "browser" : "python",
  wakeWordMode: true,
  alwaysOnActive: false, // Becomes true after first user click (unlocks browser mic + audio)
  ttsEnabled: true,
  recognition: null,
  busy: false,
  pythonWakeLoopRunning: false,
  selectedVoice: localStorage.getItem("jarvis_voice") || "en-GB-RyanNeural",
  edgeTtsAvailable: true,
  currentAudio: null,
  currentAudioUrl: null,
};

function setState(mode, badgeText, hintText) {
  state.mode = mode;
  body.dataset.state = mode;
  if (badgeText) stateBadge.textContent = badgeText;
  if (hintText) orbHint.textContent = hintText;
}

function updateEngineUI() {
  micEngineLabel.textContent = state.micEngine === "browser" ? "Browser" : "Python Mic";
}

function addHistoryItem(command, reply, timestamp, isError = false) {
  const empty = historyList.querySelector(".empty-history");
  if (empty) empty.remove();

  const item = document.createElement("div");
  item.className = "log-item";

  const meta = document.createElement("div");
  meta.className = "log-meta";
  meta.innerHTML = `<span>VOICE</span><span>${timestamp || new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}</span>`;

  const user = document.createElement("div");
  user.className = "log-user";
  user.textContent = command;

  const bot = document.createElement("div");
  bot.className = "log-bot";
  bot.style.color = isError ? "#fb7185" : "";
  bot.textContent = reply;

  item.append(meta, user, bot);
  historyList.prepend(item);
}

function stopSpeaking() {
  if (state.currentAudio) {
    try {
      state.currentAudio.pause();
      state.currentAudio.currentTime = 0;
    } catch (_) {}
    state.currentAudio = null;
  }
  if (state.currentAudioUrl) {
    URL.revokeObjectURL(state.currentAudioUrl);
    state.currentAudioUrl = null;
  }
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
}

function stopBrowserRecognition() {
  if (state.recognition) {
    const rec = state.recognition;
    state.recognition = null;
    try {
      rec.onend = null;
      rec.onerror = null;
      rec.onresult = null;
      rec.abort();
    } catch (_) {}
  }
}

function speakBrowserFallback(text, stayVisualMode = "speaking") {
  return new Promise((resolve) => {
    if (!("speechSynthesis" in window) || !text) {
      resolve();
      return;
    }
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.rate = 1.04;
    utterance.pitch = 1.0;
    if (stayVisualMode === "speaking") {
      setState("speaking", "SPEAKING", 'Say "Jarvis" again when ready, or tap to interrupt');
    }
    utterance.onend = () => resolve();
    utterance.onerror = () => resolve();
    window.speechSynthesis.speak(utterance);
  });
}

async function speakText(text, stayVisualMode = "speaking") {
  if (!state.ttsEnabled || !text) return;

  stopSpeaking();

  if (state.selectedVoice === "browser") {
    await speakBrowserFallback(text, stayVisualMode);
    return;
  }

  if (state.edgeTtsAvailable) {
    try {
      const res = await fetch("/api/tts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          text,
          voice: state.selectedVoice,
          rate: "+4%",
        }),
      });

      if (res.status === 503) {
        state.edgeTtsAvailable = false;
      } else if (res.ok) {
        const blob = await res.blob();
        const url = URL.createObjectURL(blob);
        state.currentAudioUrl = url;
        const audio = new Audio(url);
        state.currentAudio = audio;

        if (stayVisualMode === "speaking") {
          setState("speaking", "SPEAKING", 'Say "Jarvis" again when ready, or tap to interrupt');
        }

        await new Promise((resolve) => {
          audio.onended = () => {
            stopSpeaking();
            resolve();
          };
          audio.onerror = () => {
            stopSpeaking();
            resolve();
          };
          audio.play().catch(() => {
            stopSpeaking();
            resolve();
          });
        });
        return;
      }
    } catch (_) {
      // Fall through to browser speechSynthesis
    }
  }

  await speakBrowserFallback(text, stayVisualMode);
}

function resumeStandbyOrIdle() {
  state.busy = false;
  if (state.wakeWordMode && state.alwaysOnActive) {
    startWakeStandby();
  } else {
    setState("idle", "READY TO LISTEN", 'Click the orb once to start — then just say "Jarvis"');
  }
}

async function runCommand(command) {
  const clean = (command || "").trim();
  if (!clean) {
    resumeStandbyOrIdle();
    return;
  }

  stopBrowserRecognition();
  state.busy = true;
  heardText.textContent = clean;
  heardText.classList.remove("muted");
  setState("processing", "WORKING ON IT", "Running your command through main.py...");

  try {
    const res = await fetch("/api/command", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        command: clean,
        local_tts: false,
      }),
    });

    const data = await res.json();
    const reply = data.reply || "Done.";
    replyText.textContent = reply;
    addHistoryItem(clean, reply, data.timestamp, !data.ok);

    await speakText(reply);
    resumeStandbyOrIdle();
  } catch (err) {
    const msg = "Could not reach app.py server. Make sure python app.py is running.";
    replyText.textContent = msg;
    addHistoryItem(clean, msg, null, true);
    state.busy = false;
    setState("error", "SERVER ERROR", "Check that app.py is running, then click the orb");
  }
}

// ==========================================================
// ONE-SHOT COMMAND LISTENING (After "Jarvis" -> "Yes Sir.")
// ==========================================================
function listenForCommandBrowser() {
  if (!SpeechRecognition) {
    listenForCommandPython();
    return;
  }

  stopBrowserRecognition();
  const recognition = new SpeechRecognition();
  state.recognition = recognition;
  recognition.lang = "en-IN";
  recognition.continuous = false;
  recognition.interimResults = true;
  recognition.maxAlternatives = 1;

  let finalTranscript = "";
  let hadError = false;

  setState("listening", "JARVIS ACTIVE — SPEAK COMMAND", "Listening for your command...");
  heardText.textContent = "Listening for command...";
  heardText.classList.add("muted");

  recognition.onresult = (event) => {
    let interim = "";
    for (let i = event.resultIndex; i < event.results.length; i++) {
      const piece = event.results[i][0].transcript;
      if (event.results[i].isFinal) {
        finalTranscript += piece;
      } else {
        interim += piece;
      }
    }
    const preview = (finalTranscript || interim).trim();
    if (preview) {
      heardText.textContent = preview;
      heardText.classList.remove("muted");
    }
  };

  recognition.onerror = (event) => {
    hadError = true;
    state.recognition = null;
    const code = event.error || "unknown";
    if (code === "network" || code === "service-not-allowed") {
      state.micEngine = "python";
      updateEngineUI();
      listenForCommandPython();
      return;
    }
    // Timeout or silence -> quietly return to standby
    resumeStandbyOrIdle();
  };

  recognition.onend = () => {
    state.recognition = null;
    if (hadError) return;
    if (finalTranscript.trim()) {
      runCommand(finalTranscript.trim());
    } else {
      resumeStandbyOrIdle();
    }
  };

  try {
    recognition.start();
  } catch (e) {
    resumeStandbyOrIdle();
  }
}

async function listenForCommandPython() {
  state.busy = true;
  setState("listening", "JARVIS ACTIVE (PYTHON MIC)", "Speak your command now...");
  heardText.textContent = "Listening via Python Mic...";
  heardText.classList.add("muted");

  try {
    const res = await fetch("/api/listen", { method: "POST" });
    const data = await res.json();
    if (data.ok && data.transcript) {
      await runCommand(data.transcript);
    } else {
      resumeStandbyOrIdle();
    }
  } catch (err) {
    state.busy = false;
    setState("error", "CONNECTION ERROR", "Check that app.py is running");
  }
}

async function onWakeTriggered(trailingCommand = "") {
  stopBrowserRecognition();
  state.busy = true;

  if (trailingCommand && trailingCommand.length > 1) {
    heardText.textContent = trailingCommand;
    heardText.classList.remove("muted");
    await runCommand(trailingCommand);
    return;
  }

  // Classic Jarvis response: "Yes Sir." -> listen for command
  replyText.textContent = "Yes Sir.";
  setState("listening", "YES SIR — LISTENING...", "Say your command now");
  await speakText("Yes Sir.", "quiet");

  if (!state.alwaysOnActive && state.wakeWordMode) {
    state.busy = false;
    return;
  }

  if (state.micEngine === "browser" && SpeechRecognition) {
    listenForCommandBrowser();
  } else {
    listenForCommandPython();
  }
}

// ==========================================================
// CONTINUOUS WAKE-WORD STANDBY ("Jarvis" only, ignores rest)
// ==========================================================
function startBrowserStandby() {
  if (!SpeechRecognition) {
    state.micEngine = "python";
    updateEngineUI();
    startPythonWakeLoop();
    return;
  }

  stopBrowserRecognition();
  const recognition = new SpeechRecognition();
  state.recognition = recognition;
  recognition.lang = "en-IN";
  recognition.continuous = true;
  recognition.interimResults = true;
  recognition.maxAlternatives = 1;

  setState("standby", 'STANDBY • SAY "JARVIS"', "Listening continuously in background — other speech is ignored");

  recognition.onresult = (event) => {
    if (state.busy || !state.alwaysOnActive || !state.wakeWordMode) return;

    for (let i = event.resultIndex; i < event.results.length; i++) {
      const text = (event.results[i][0].transcript || "").trim();
      const match = text.match(WAKE_REGEX);
      if (match) {
        const trailing = (match[1] || "").trim();
        // Wait briefly only if it's interim and user might still be finishing "Jarvis open..."
        if (!event.results[i].isFinal && trailing.length > 0) {
          return;
        }
        onWakeTriggered(trailing);
        return;
      }
    }
  };

  recognition.onerror = (event) => {
    const code = event.error || "unknown";
    if (code === "network" || code === "service-not-allowed") {
      stopBrowserRecognition();
      state.micEngine = "python";
      updateEngineUI();
      replyText.textContent = `Browser mic returned "${code}". Switched to continuous Python Mic standby.`;
      startPythonWakeLoop();
      return;
    }
    if (code === "not-allowed") {
      state.alwaysOnActive = false;
      stopBrowserRecognition();
      replyText.textContent = "Microphone permission denied. Allow mic access in your browser, or switch to Python Mic.";
      setState("error", "MIC BLOCKED", "Allow microphone permission, then click the orb");
    }
  };

  recognition.onend = () => {
    state.recognition = null;
    // Automatically restart standby if still active and not busy running a command
    if (state.alwaysOnActive && state.wakeWordMode && !state.busy && state.micEngine === "browser") {
      setTimeout(() => {
        if (state.alwaysOnActive && state.wakeWordMode && !state.busy) {
          startBrowserStandby();
        }
      }, 220);
    }
  };

  try {
    recognition.start();
  } catch (e) {
    setTimeout(() => {
      if (state.alwaysOnActive && state.wakeWordMode && !state.busy) {
        startBrowserStandby();
      }
    }, 450);
  }
}

async function startPythonWakeLoop() {
  if (state.pythonWakeLoopRunning) return;
  state.pythonWakeLoopRunning = true;

  setState("standby", 'STANDBY • SAY "JARVIS" (PYTHON)', "Listening continuously via main.py mic — other speech is ignored");

  while (state.alwaysOnActive && state.wakeWordMode && state.micEngine === "python") {
    if (state.busy) {
      await new Promise((r) => setTimeout(r, 250));
      continue;
    }

    try {
      const res = await fetch("/api/listen-wake", { method: "POST" });
      const data = await res.json();

      if (!state.alwaysOnActive || !state.wakeWordMode || state.micEngine !== "python") break;

      if (data.ok && data.wake) {
        await onWakeTriggered(data.command || "");
        // Wait until command execution finishes
        while (state.busy && state.alwaysOnActive) {
          await new Promise((r) => setTimeout(r, 250));
        }
        setState("standby", 'STANDBY • SAY "JARVIS" (PYTHON)', "Listening continuously via main.py mic — other speech is ignored");
      } else if (!data.ok && data.error) {
        replyText.textContent = `Python mic error: ${data.error}`;
        state.alwaysOnActive = false;
        setState("error", "MIC ISSUE", "Click the orb to retry");
        break;
      }
    } catch (err) {
      replyText.textContent = "Lost connection to app.py. Make sure python app.py is running.";
      state.alwaysOnActive = false;
      setState("error", "SERVER ERROR", "Check app.py and click the orb");
      break;
    }
  }

  state.pythonWakeLoopRunning = false;
}

function startWakeStandby() {
  if (!state.alwaysOnActive || !state.wakeWordMode) return;
  if (state.micEngine === "browser" && SpeechRecognition) {
    startBrowserStandby();
  } else {
    startPythonWakeLoop();
  }
}

function stopAllListening() {
  state.alwaysOnActive = false;
  state.busy = false;
  stopSpeaking();
  stopBrowserRecognition();
  setState("idle", "STANDBY PAUSED", 'Click the orb to turn continuous "Jarvis" listening back on');
}

// Central Orb Click Handler (Never focuses text input!)
function handleOrbClick(e) {
  e.preventDefault();
  e.stopPropagation();

  // Interrupt speaking right away and listen for command
  if (state.mode === "speaking") {
    stopSpeaking();
    onWakeTriggered("");
    return;
  }

  // Wake Word Mode ON: first click turns continuous standby ON; clicking again pauses it
  if (state.wakeWordMode) {
    if (!state.alwaysOnActive) {
      state.alwaysOnActive = true;
      startWakeStandby();
    } else if (state.mode === "standby") {
      stopAllListening();
    } else if (state.mode === "error" || state.mode === "idle") {
      state.alwaysOnActive = true;
      startWakeStandby();
    }
    return;
  }

  // Tap-to-Talk Mode (if user toggled Wake Word OFF)
  if (state.busy) return;
  stopSpeaking();
  if (state.micEngine === "browser" && SpeechRecognition) {
    listenForCommandBrowser();
  } else {
    listenForCommandPython();
  }
}

// Event Listeners
micOrb.addEventListener("click", handleOrbClick);

micEngineBtn.addEventListener("click", () => {
  const wasActive = state.alwaysOnActive;
  stopBrowserRecognition();
  state.micEngine = state.micEngine === "browser" ? "python" : "browser";
  updateEngineUI();
  replyText.textContent =
    state.micEngine === "python"
      ? "Switched to Python Mic (uses main.py SpeechRecognition)."
      : "Switched to Browser Mic (uses Chrome/Edge Speech API).";
  if (wasActive && state.wakeWordMode) {
    state.alwaysOnActive = true;
    startWakeStandby();
  }
});

wakeWordBtn.addEventListener("click", () => {
  state.wakeWordMode = !state.wakeWordMode;
  wakeWordBtn.classList.toggle("active", state.wakeWordMode);
  wakeWordBtn.setAttribute("aria-pressed", String(state.wakeWordMode));
  wakeWordLabel.textContent = state.wakeWordMode ? 'Wake: "Jarvis"' : "Tap-to-Talk";

  if (state.wakeWordMode) {
    state.alwaysOnActive = true;
    startWakeStandby();
  } else {
    stopAllListening();
    setState("idle", "TAP-TO-TALK MODE", "Click the orb whenever you want to speak");
  }
});

if (voiceSelect) {
  voiceSelect.value = state.selectedVoice;
  voiceSelect.addEventListener("change", async () => {
    state.selectedVoice = voiceSelect.value;
    localStorage.setItem("jarvis_voice", state.selectedVoice);
    if (state.ttsEnabled && !state.busy) {
      await speakText("Voice updated, Sir.");
      resumeStandbyOrIdle();
    }
  });
}

ttsBtn.addEventListener("click", () => {
  state.ttsEnabled = !state.ttsEnabled;
  ttsBtn.classList.toggle("active", state.ttsEnabled);
  ttsBtn.setAttribute("aria-pressed", String(state.ttsEnabled));
  ttsLabel.textContent = state.ttsEnabled ? "Voice On" : "Muted";
  if (!state.ttsEnabled) stopSpeaking();
});

clearLogBtn.addEventListener("click", () => {
  historyList.innerHTML = `<div class="empty-history">Your spoken commands and responses will appear here.</div>`;
});

// Quick command chips & launch tiles
document.querySelectorAll("[data-cmd]").forEach((btn) => {
  btn.addEventListener("click", () => {
    const cmd = btn.getAttribute("data-cmd");
    if (!state.busy) runCommand(cmd);
  });
});

// Optional secondary text input
textForm.addEventListener("submit", (e) => {
  e.preventDefault();
  const cmd = textInput.value.trim();
  if (!cmd || state.busy) return;
  textInput.value = "";
  runCommand(cmd);
});

// Check backend status on load
async function checkStatus() {
  updateEngineUI();
  try {
    const res = await fetch("/api/status");
    const data = await res.json();
    state.edgeTtsAvailable = Boolean(data.edge_tts_available);
    if (data.main_loaded) {
      const voiceTag = state.edgeTtsAvailable ? "Edge-TTS Ready" : "Install edge-tts";
      connectionStatus.textContent = `Connected to main.py · ${voiceTag}`;
      siteCountPill.textContent = `${data.sites_count} sites`;
    } else {
      connectionStatus.textContent = "main.py import issue";
      replyText.textContent = data.main_error || "Check imports in main.py.";
    }
  } catch (err) {
    connectionStatus.textContent = "Run: python app.py";
  }
}

checkStatus();