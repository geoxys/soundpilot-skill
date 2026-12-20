# SoundSetGo skill

This skill turns an AI assistant (Claude, ChatGPT, Gemini, Copilot…) into a helper for **SoundSetGo**, the music app for Mac, iPad
and Windows: effects rack for guitar, voice and synth, soundboard and looper, tuner, metronome, backing tracks, sound
checks, setlists and recording.

Ask it, in your own language:

- **how something works** — “How do I loop my guitar with a foot pedal?”, “Which module helps me set the PA?”
- **why something does not work** — no sound, crackling, feedback, latency, a pedal that does nothing
- **to make a file you import in the app** — “A warm blues crunch”, “A 6/8 ballad groove”, “A soundboard for a quiz night”

It creates effect presets (`.fx`), drum grooves (`.sprhythm`), backing tracks (`.spsong` or ChordPro) and soundboards
(`.sbpack`).

## Install

| Assistant | How |
|---|---|
| **Claude Code** | `claude plugin marketplace add geoxys/soundpilot-skill` then `claude plugin install soundpilot@soundpilot` |
| **Claude** (web, desktop) | Download `soundpilot-skill.zip` from the releases and add it in the Skills settings |
| **ChatGPT** | Download `soundpilot-skill.zip` and upload it in the Skills tab |
| **Gemini** (web or Mac app) | Download `soundpilot-skill-gemini.zip` and upload it as a new skill |
| **Codex CLI** | Copy `skills/soundpilot/` into `~/.agents/skills/` |
| **GitHub Copilot** (VS Code, CLI) | Copy `skills/soundpilot/` into `~/.copilot/skills/` |

Menus move and some plans do not offer skills: if you cannot find the option, look for “skills” in your assistant's help.

## What it runs

The skill is made of text files plus three Python scripts (standard library only). The assistant may run them to check or
build the file you asked for. They read the files given to them and write the requested output. They make no network
request, collect nothing and need no account. One optional command, `make_sbpack.py --install-pc`, adds a soundboard
directly to the SoundSetGo data folder on Windows; the skill tells the assistant to use it only when you ask for it.

The reference texts are written in French with the English names of modules and settings; the assistant answers in your
language.

## License

Proprietary, all rights reserved: free to install and use unmodified with SoundSetGo; no modification, redistribution or
reverse engineering.
The files it creates for you are yours. Complete terms: [LICENSE](LICENSE).

## En français

Cette skill fait de ton assistant IA un assistant d'utilisation de SoundSetGo : il explique chaque module, dépanne l'audio
et fabrique des fichiers à importer (effets, rythmes, accompagnements, soundboards). Installation : tableau ci-dessus. Licence propriétaire : utilisation libre, ni modification ni redistribution.
