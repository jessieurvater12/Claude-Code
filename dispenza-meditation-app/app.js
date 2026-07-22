/* ---------- Content: mantras, reflections, teachings ----------
   All copy below is written independently for this app. It reflects
   general themes commonly associated with meditation and mind-body
   practice (including ideas popularized by Dr. Joe Dispenza's public
   talks), but is not quoted or transcribed from any of his copyrighted
   material. This app is unaffiliated with and not endorsed by him. */

const MANTRAS = [
  "I am not who I was yesterday.",
  "My thoughts today are shaping my body of tomorrow.",
  "I release the familiar and open to what's possible.",
  "I live now from the feeling of my future already here.",
  "Today I choose a new thought, a new feeling, a new way of being.",
  "I am the observer and the creator of my inner world.",
  "Every breath is a chance to begin again.",
  "I trade my story for my presence.",
  "Gratitude is the signal I send before the proof arrives.",
  "I am becoming someone my old habits wouldn't recognize.",
  "Stillness is where my next change begins.",
  "I no longer need the past to explain who I am today.",
  "My attention is my most valuable currency; I spend it wisely.",
  "I practice the emotion first, and let life catch up.",
  "I am calm, I am clear, I am here.",
  "Change is not something that happens to me — it's something I choose.",
  "I let go of who I think I should be and arrive as I am.",
  "My nervous system can learn safety in this very moment.",
  "I am not my reactions; I am the space that notices them.",
  "Today I move through the world a little more awake.",
  "I water the seeds I want to grow, not the ones I fear.",
  "The body believes what the mind rehearses — I choose well.",
  "I am willing to be new.",
  "One quiet mind can change an entire day.",
  "I am not in a hurry to become; I am already becoming.",
  "I meet this moment without needing it to be different.",
  "My breath is the bridge between thinking and being.",
  "I choose the version of me that responds instead of reacts.",
  "Every ending is just an unfamiliar beginning.",
  "I am both the question and the quiet that answers it.",
];

const REFLECTIONS = [
  "Most people rehearse their past. Today, try rehearsing your future instead — how would the calmest version of you sit, breathe, and speak?",
  "Your body has been listening to your mind for years. What has it learned from your last few days?",
  "You don't have to fix everything today. You only have to be a little more present than yesterday.",
  "Notice the gap between a thought arising and you believing it. That gap is where freedom lives.",
  "The emotions you practice become the personality you wear. Which one are you rehearsing right now?",
  "You are not behind. You are exactly at the point your practice has brought you to.",
  "A single slow breath can be the difference between reacting and choosing.",
  "The nervous system doesn't know the difference between a vividly imagined feeling and a lived one — use that gently and wisely.",
  "Healing isn't a straight line. Some days are just about showing up to the cushion.",
  "What would today look like if you already trusted that you were on your way somewhere good?",
  "You're allowed to outgrow a version of yourself, even one people are used to.",
  "The quality of your attention today is quietly writing tomorrow's default mood.",
  "Coming back to the breath, again and again, is not failure — it's the entire practice.",
  "Small, repeated moments of calm add up faster than one perfect hour ever could.",
  "You're not trying to empty your mind. You're learning to not be owned by it.",
];

const TEACHINGS = [
  {
    title: "Neuroplasticity & change",
    body: "The brain keeps rewiring itself in response to repeated thought and behavior throughout life. Practicing a new way of thinking, even briefly and often, is one of the simplest ways to nudge that rewiring in a chosen direction."
  },
  {
    title: "Breaking familiar patterns",
    body: "A lot of what feels like 'personality' is really a loop of familiar thoughts, moods, and reactions running on autopilot. Noticing the loop is the first step; choosing a different response, even once, starts to loosen it."
  },
  {
    title: "Leading with the feeling",
    body: "Instead of waiting for a feeling to be justified by an event, some meditation traditions practice generating it first — gratitude, ease, or confidence — as a way of training the body toward a calmer baseline state."
  },
  {
    title: "Three ways the brain operates",
    body: "Loosely: a thinking/planning mode, an emotional/memory mode, and an automatic 'runs the show without asking' mode. Meditation is largely about visiting the first two on purpose instead of only running on the third."
  },
  {
    title: "Heart-brain coherence",
    body: "Slow, even breathing tends to steady heart rhythms, and a steadier heart rhythm is associated with clearer thinking and a calmer stress response. It's a two-way street between body and mind."
  },
  {
    title: "Shifting out of stress mode",
    body: "The nervous system has a stress gear (fight-or-flight) and a rest-and-repair gear. Most relaxation and meditation techniques work by nudging the body out of the first and into the second."
  },
  {
    title: "Attention as a resource",
    body: "Some teachings borrow the metaphor of the 'observer' from physics to suggest that focused attention shapes personal experience. Treat it as a useful metaphor for where you put your focus, not a claim about physics itself."
  },
  {
    title: "Presence over identity",
    body: "A recurring theme across many contemplative practices: you are not obligated to keep re-enacting the same story about who you are. Presence is simply showing up to this moment without needing it to match the old one."
  },
];

/* ---------- Utilities ---------- */

function todayKey(d = new Date()) {
  return d.toISOString().slice(0, 10);
}

function hashString(s) {
  let h = 0;
  for (let i = 0; i < s.length; i++) {
    h = (h * 31 + s.charCodeAt(i)) >>> 0;
  }
  return h;
}

function pickDailyIndex(arr, seedKey) {
  return hashString(seedKey) % arr.length;
}

function pickRandomIndex(arr, excludeIndex) {
  if (arr.length <= 1) return 0;
  let idx;
  do {
    idx = Math.floor(Math.random() * arr.length);
  } while (idx === excludeIndex);
  return idx;
}

function formatDateNice(d = new Date()) {
  return d.toLocaleDateString(undefined, { weekday: "long", month: "long", day: "numeric" });
}

/* ---------- State ---------- */

const STORAGE_KEY = "elevate.state.v1";

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) return JSON.parse(raw);
  } catch (e) { /* ignore corrupt storage */ }
  return { streak: 0, totalSessions: 0, totalMinutes: 0, lastCompletedDate: null };
}

function saveState(state) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
}

let state = loadState();

let currentMantraIndex = pickDailyIndex(MANTRAS, todayKey());
let currentReflectionIndex = pickDailyIndex(REFLECTIONS, "r-" + todayKey());

/* ---------- Rendering: Home ---------- */

const els = {
  todayDate: document.getElementById("today-date"),
  mantraText: document.getElementById("mantra-text"),
  mantraSub: document.getElementById("mantra-sub"),
  shuffleBtn: document.getElementById("shuffle-btn"),
  gotoMeditateBtn: document.getElementById("goto-meditate-btn"),
  streakValue: document.getElementById("streak-value"),
  totalValue: document.getElementById("total-value"),
  minutesValue: document.getElementById("minutes-value"),
  reflectionText: document.getElementById("reflection-text"),
  timerMantra: document.getElementById("timer-mantra"),
  ringProgress: document.getElementById("ring-progress"),
  timeDisplay: document.getElementById("time-display"),
  breathDot: document.getElementById("breath-dot"),
  breathLabel: document.getElementById("breath-label"),
  presets: document.getElementById("presets"),
  customMins: document.getElementById("custom-mins"),
  startPauseBtn: document.getElementById("start-pause-btn"),
  resetBtn: document.getElementById("reset-btn"),
  chimeToggle: document.getElementById("chime-toggle"),
  teachingsGrid: document.getElementById("teachings-grid"),
};

function renderMantra() {
  els.mantraText.textContent = `"${MANTRAS[currentMantraIndex]}"`;
  els.timerMantra.textContent = `"${MANTRAS[currentMantraIndex]}"`;
}

function renderStats() {
  els.streakValue.textContent = state.streak;
  els.totalValue.textContent = state.totalSessions;
  els.minutesValue.textContent = state.totalMinutes;
}

function renderReflection() {
  els.reflectionText.textContent = REFLECTIONS[currentReflectionIndex];
}

function renderTeachings() {
  els.teachingsGrid.innerHTML = TEACHINGS.map(t => `
    <div class="teaching-card">
      <h3>${t.title}</h3>
      <p>${t.body}</p>
    </div>
  `).join("");
}

function initHome() {
  els.todayDate.textContent = formatDateNice();
  renderMantra();
  renderStats();
  renderReflection();
}

els.shuffleBtn.addEventListener("click", () => {
  currentMantraIndex = pickRandomIndex(MANTRAS, currentMantraIndex);
  renderMantra();
});

els.gotoMeditateBtn.addEventListener("click", () => {
  switchView("meditate");
});

/* ---------- View switching ---------- */

const tabs = document.querySelectorAll(".tab");
const views = document.querySelectorAll(".view");

function switchView(name) {
  tabs.forEach(t => t.classList.toggle("active", t.dataset.view === name));
  views.forEach(v => v.classList.toggle("active", v.id === `view-${name}`));
}

tabs.forEach(tab => {
  tab.addEventListener("click", () => switchView(tab.dataset.view));
});

/* ---------- Meditation timer ---------- */

const RING_CIRCUMFERENCE = 2 * Math.PI * 100;
els.ringProgress.style.strokeDasharray = `${RING_CIRCUMFERENCE}`;

let totalSeconds = 10 * 60;
let remainingSeconds = totalSeconds;
let timerInterval = null;
let breathInterval = null;
let isRunning = false;
let sessionMinutesPlanned = 10;

function setPreset(mins, presetEl) {
  document.querySelectorAll(".preset").forEach(p => p.classList.remove("active"));
  if (presetEl) presetEl.classList.add("active");
  sessionMinutesPlanned = mins;
  totalSeconds = mins * 60;
  remainingSeconds = totalSeconds;
  els.customMins.value = "";
  updateTimeDisplay();
  updateRing();
}

els.presets.addEventListener("click", (e) => {
  const btn = e.target.closest(".preset");
  if (!btn || isRunning) return;
  setPreset(Number(btn.dataset.mins), btn);
});

els.customMins.addEventListener("input", () => {
  if (isRunning) return;
  const val = Number(els.customMins.value);
  if (val > 0) {
    document.querySelectorAll(".preset").forEach(p => p.classList.remove("active"));
    sessionMinutesPlanned = val;
    totalSeconds = val * 60;
    remainingSeconds = totalSeconds;
    updateTimeDisplay();
    updateRing();
  }
});

function updateTimeDisplay() {
  const m = Math.floor(remainingSeconds / 60).toString().padStart(2, "0");
  const s = Math.floor(remainingSeconds % 60).toString().padStart(2, "0");
  els.timeDisplay.textContent = `${m}:${s}`;
}

function updateRing() {
  const fraction = totalSeconds > 0 ? remainingSeconds / totalSeconds : 0;
  els.ringProgress.style.strokeDashoffset = `${RING_CIRCUMFERENCE * (1 - fraction)}`;
}

function startBreathing() {
  els.breathDot.classList.add("inhale");
  els.breathLabel.textContent = "Breathe in";
  let phase = "inhale";
  breathInterval = setInterval(() => {
    phase = phase === "inhale" ? "exhale" : "inhale";
    els.breathDot.classList.toggle("inhale", phase === "inhale");
    els.breathDot.classList.toggle("exhale", phase === "exhale");
    els.breathLabel.textContent = phase === "inhale" ? "Breathe in" : "Breathe out";
  }, 4000);
}

function stopBreathing() {
  clearInterval(breathInterval);
  breathInterval = null;
  els.breathDot.classList.remove("inhale", "exhale");
  els.breathLabel.textContent = "Ready";
}

function tick() {
  remainingSeconds -= 1;
  if (remainingSeconds <= 0) {
    remainingSeconds = 0;
    updateTimeDisplay();
    updateRing();
    completeSession();
    return;
  }
  updateTimeDisplay();
  updateRing();
}

function startTimer() {
  isRunning = true;
  els.startPauseBtn.textContent = "Pause";
  els.breathLabel.textContent = "Settling in…";
  if (els.chimeToggle.checked) playChime(660);
  startBreathing();
  timerInterval = setInterval(tick, 1000);
}

function pauseTimer() {
  isRunning = false;
  els.startPauseBtn.textContent = "Resume";
  clearInterval(timerInterval);
  stopBreathing();
}

function resetTimer() {
  isRunning = false;
  clearInterval(timerInterval);
  stopBreathing();
  remainingSeconds = totalSeconds;
  els.startPauseBtn.textContent = "Begin";
  updateTimeDisplay();
  updateRing();
}

function completeSession() {
  isRunning = false;
  clearInterval(timerInterval);
  stopBreathing();
  els.startPauseBtn.textContent = "Begin";
  els.breathLabel.textContent = "Session complete";
  if (els.chimeToggle.checked) playChime(880);
  recordSession(sessionMinutesPlanned);
}

els.startPauseBtn.addEventListener("click", () => {
  if (remainingSeconds <= 0) {
    resetTimer();
    return;
  }
  if (isRunning) {
    pauseTimer();
  } else {
    startTimer();
  }
});

els.resetBtn.addEventListener("click", resetTimer);

/* ---------- Streak & session tracking ---------- */

function dayBefore(dateKey) {
  const d = new Date(dateKey + "T00:00:00");
  d.setDate(d.getDate() - 1);
  return todayKey(d);
}

function recordSession(minutes) {
  const today = todayKey();
  if (state.lastCompletedDate === today) {
    // already logged a session today, keep the streak but add to totals
  } else if (state.lastCompletedDate === dayBefore(today)) {
    state.streak += 1;
  } else {
    state.streak = 1;
  }
  state.lastCompletedDate = today;
  state.totalSessions += 1;
  state.totalMinutes += minutes;
  saveState(state);
  renderStats();
}

/* ---------- Chime (Web Audio, no external assets) ---------- */

let audioCtx = null;

function playChime(freq) {
  try {
    audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = "sine";
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(0.0001, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.25, audioCtx.currentTime + 0.05);
    gain.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + 2.2);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + 2.3);
  } catch (e) {
    // Web Audio unavailable; fail silently.
  }
}

/* ---------- Init ---------- */

initHome();
renderTeachings();
updateTimeDisplay();
updateRing();
