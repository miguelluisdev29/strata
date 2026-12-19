# Strata

**Watch your Git history unfold, one commit at a time.**

Which files keep changing together? Strata turns a local repository into a single interactive HTML file. Play through a refactor, pause on a commit, then select a file to see its most frequent companions.

[![Strata replay showing shared changes across six directories](docs/preview.png)](docs/index.html)

[Watch the 21-second walkthrough in Portuguese](docs/demo.mp4)

## Try the replay

Download the repository and open [docs/index.html](docs/index.html) in a browser. Press **Play** to rewind the 132-commit fictional audio editor. At the end, select `studio/transport.ts` and check how often it changed alongside the audio mixer.

## Map your own repository

From the Strata directory, with Python 3.10+ and Git available, run

~~~sh
python strata.py /path/to/repo --limit 500 -o strata-report.html
~~~

Open the printed file URL. No package installs, server, tokens or network connection required. Choose a new output name for each run. Existing files are protected from overwrites.

**Keep private reports private.** They embed the repository name, paths, abbreviated commit IDs, dates, subjects and line counts. The default report name is ignored by Git. Never place sensitive reports in the public docs directory.

## Reading the map

- Each dot represents a path. Color groups paths by top-level directory. Larger dots have appeared in more commits.
- White rings identify the current change. Lines join files edited together. Select a dot or a file in the activity list to focus its links.
- The histogram shows additions plus deletions on a square-root scale. Drag the slider to seek. With page focus, use Space to toggle playback and the arrow keys to step.
- A shared count of **4 / 10** means the other file appeared in four of the ten eligible commits touching the selected file. Check the commits before inferring a dependency.

## What the replay covers

Strata reverses a topological Git log from HEAD, skipping merge commits. The map accumulates activity within that window. Deleted paths remain visible, renames count as separate paths and binary edits contribute zero lines. Commits touching over 30 paths contribute activity but no pairs.

For stable positions the map reserves slots for the 100 most active paths across the entire window. At most 450 connections are drawn, prioritizing highlights and high counts. The inspector lists the first 100 paths of each commit. A frame can be empty if its paths fall outside the map. Reduce the limit on very large repositories.

## Develop

~~~sh
python -m unittest
node --test analyze.test.js
python demo.py
~~~

Node 22 is only needed for the JavaScript tests. Edit map.html and analyze.js, then rebuild the public example with demo.py. The demo generator uses a fixed random seed and never reads your Git history.
