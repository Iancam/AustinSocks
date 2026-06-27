# Austin Socks 🧦

A simulation of sock loss over time — modeled as a Markov process across your washing machine, dryer, and daily life.

This guide will get you from zero to running the simulation, even if you haven't touched code since college.

---

## What this does

The simulation models a drawer of socks over 4 years. Every "laundry day" (every 14 days), there's a small probability that a sock gets lost in the washing machine, the dryer, or somewhere on the walk home. At the end it tells you how many socks you've lost and where they went.

---

## Getting Started

### Step 1 — Open Terminal

Terminal is a built-in app on your Mac. It lets you type commands directly to your computer.

1. Press **Command (⌘) + Space** to open Spotlight Search
2. Type **Terminal** and press **Enter**

You'll see a window with a blinking cursor. That's normal — it's waiting for you to type something.

---

### Step 2 — Install Homebrew (a Mac package manager)

Homebrew is a tool that makes it easy to install developer software on a Mac. Paste this entire line into Terminal and press **Enter**:

```
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

It will ask for your Mac password. Type it (you won't see anything appear — that's normal) and press **Enter**. This may take a few minutes.

> If it asks you to install "Xcode Command Line Tools", say yes.

---

### Step 3 — Install uv (a Python tool runner)

`uv` is a fast, modern tool for running Python programs. After Homebrew finishes, paste this into Terminal:

```
brew install uv
```

---

### Step 4 — Install Visual Studio Code (a code editor)

VS Code is a free, beginner-friendly code editor. Install it via Homebrew:

```
brew install --cask visual-studio-code
```

Once it finishes, you can open it from your Applications folder like any other Mac app.

---

### Step 5 — Get the project files

While you're at it, open VS Code and go to **File → Open Folder**, then select the AustinSocks folder — that way you can browse and edit the files easily.

If Ian sent you a zip file, double-click it to unzip it, then note where the folder ended up (probably your Downloads or Desktop).

Then in Terminal, navigate into it — replace the path below with wherever your folder actually is:

```
cd ~/Downloads/AustinSocks
```

> **Tip:** `cd` stands for "change directory" — it's how you move into a folder in Terminal.

---

### Step 6 — Run the simulation

Once you're inside the project folder, run:

```
uv run simulation.py
```

That's it. `uv` will handle everything automatically — no separate install step needed.

You'll see output showing the sock counts after each laundry day, ending with something like:

```
Final state: {'laundry_days': 104, 'stocks': {'socks': 19, ...}}
Number of lost socks: 9
```

---

## Tweaking the simulation

Open `simulation.py` in VS Code (it should already be open if you followed Step 5). The interesting numbers are near the top of the file:

| Variable           | What it controls          | Default             |
| ------------------ | ------------------------- | ------------------- |
| `laundry_day_freq` | Days between laundry days | `14`                |
| `simulation_days`  | Total days to simulate    | `365 * 4` (4 years) |
| `sockTupleSize`    | Socks per pair            | `2`                 |

The loss probabilities are in the `flows` list a bit further down — `0.01` means a 1% chance of losing a sock at that location each laundry day.
