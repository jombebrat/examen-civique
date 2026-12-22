# Clips Instagram

Sources des dix clips (un dossier par clip) : `s.js` dessine chaque image, `snd.py` compose le son, `scripts.py` contient les textes.

1. `voix.py` lit les textes (Kokoro, voix `ff_siwis`) et écrit les repères `m.js`.
2. `film.py <clip>` filme la page image par image (Playwright, ffmpeg) ; `film.py <clip> s 1 5 9` dessine seulement quelques instants.
3. `fin.sh <clip> <nom>` ajoute le son.

Le chemin de travail est `/home/claude/clips`. La fin commune (coq animé, `signature.flac`) est la même pour tous les clips ; les images du coq viennent de `assets/mascotte.mp4`.
