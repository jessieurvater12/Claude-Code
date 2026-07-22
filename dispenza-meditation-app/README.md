# Elevate — Daily Mantra & Meditation

A small, self-contained web app: a daily affirmation, a meditation countdown
timer with a breathing guide and soft chimes, streak/session tracking, and a
short page of ideas commonly associated with meditation and mind-body practice
(including themes popularized by Dr. Joe Dispenza's public talks).

No build step, no dependencies, no backend — just static HTML/CSS/JS.

## Run it

Open `index.html` directly in a browser, or serve the folder locally:

```bash
cd dispenza-meditation-app
python3 -m http.server 8000
# then visit http://localhost:8000
```

## What's inside

- **Today** — a mantra that rotates once per day (deterministic by date), a
  "show me another" shuffle, and a streak/session/minutes tracker stored in
  `localStorage`.
- **Meditate** — countdown timer with 3/10/20/30-minute presets or a custom
  duration, an animated breathing guide, and optional start/finish chimes
  generated with the Web Audio API (no audio files needed). Completing a
  session updates your streak.
- **Teachings** — short, independently written summaries of general themes
  (neuroplasticity, nervous-system regulation, present-moment awareness,
  etc.). These are original explanations, not quotes or transcripts.

## Note

This app is a fan-made, independent project for educational and
inspirational use. It is not affiliated with, endorsed by, or reviewed by
Dr. Joe Dispenza or his organizations, and it is not a substitute for medical
or mental health advice.
