{
  "format": "soundpilot.fx",
  "formatVersion": 1,
  "generator": "skill-soundpilot/1.0",
  "author": "Exemple SoundSetGo",
  "pack": "Exemple — soirée funk & électro",
  "defaultCategory": "user",
  "effects": [
    {
      "id": "exemple.funk-chank-sec",
      "name": "Funk — chank sec compressé",
      "gear": "Type S micro intermédiaire • US Clean clair",
      "category": "funkSoul",
      "scope": "guitar",
      "notes": "Rythmique funk / disco. Part de « Nile Rodgers — Le Freak », un peu plus brillant, avec un peu plus de réverbe.",
      "base": "funk-nilerodgers",
      "params": {
        "reverbMix": 5
      },
      "adjust": {
        "ampTreble": 1,
        "level": -0.5
      }
    },
    {
      "id": "exemple.basse-slap-brillante",
      "name": "Basse — slap brillant",
      "gear": "Basse type J • Cali Solid 800",
      "category": "bass",
      "scope": "guitar",
      "notes": "Slap. Part de « Marcus Miller — Slap », attaque plus marquée et un peu plus de présence.",
      "base": "marcusmiller",
      "params": {
        "instr": {
          "trsOn": true,
          "trsAttack": 0.4
        }
      },
      "adjust": {
        "ampPresence": 1
      }
    },
    {
      "id": "exemple.voix-robot-vocodeur",
      "name": "Voix — Robot vocodeur, plus de voix nature",
      "gear": "Chant • vocodeur",
      "category": "voiceVocoder",
      "scope": "voice",
      "notes": "Part de « Voix — Robot (vocodeur) » (voice-vocorobot), avec un peu plus de réverbe et 1 dB de plus.",
      "base": "voice-vocorobot",
      "adjust": {
        "reverbMix": 4,
        "level": 1
      }
    },
    {
      "id": "exemple.synthwave-lead-neon",
      "name": "Synthwave — lead néon, écho plus long",
      "gear": "Synthé / clavier",
      "category": "electro",
      "scope": "synth",
      "notes": "Pour un clavier ou un synthé branché en ligne. Part de « Synthwave — Lead » (synthwave-lead), écho un peu plus présent.",
      "base": "synthwave-lead",
      "adjust": {
        "delayMix": 4,
        "reverbMix": 3
      }
    }
  ]
}
