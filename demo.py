"""Build the public demo with a deterministic fictional history."""
from datetime import date, timedelta
import random
from pathlib import Path
from strata import render

rng = random.Random(34)
modules = {
    "audio": "mixer gain limiter input output reverb delay filter chorus pan compressor pitch sample envelope noise eq",
    "studio": "timeline tracks editor shortcuts clipboard grid cursor zoom transport session selection ruler history layout tools",
    "midi": "clock device velocity notes mapping learn input output message channel control sustain",
    "sync": "socket events room peer queue latency state retry transport broadcast protocol client",
    "storage": "cache project export import codec schema index snapshot presets metadata",
    "ui": "meter knob slider theme piano toolbar panel waveform dialog menu spectrum icons button toast",
}
groups = [[f"{folder}/{name}.ts" for name in names.split()] for folder,names in modules.items()]
titles = ["Connect {} to {}", "Test {} during {} updates", "Reduce allocations in {} and {}",
          "Handle {} changes in {}", "Restore {} after {} resets", "Refactor {} and {}"]
commits = []
for i in range(132):
    group = rng.choice(groups[:min(6, 1+i//6)])
    paths = rng.sample(group, rng.randint(2,5))
    if i % 3:
        paths += rng.sample(rng.choice(groups), 2)
    if i % 4 == 0:
        paths += ["audio/mixer.ts", "studio/transport.ts"]
    files = [[p, rng.randint(1,92), rng.randint(0,38)] for p in dict.fromkeys(paths)]
    title = rng.choice(titles).format(*(Path(p).stem for p in paths[:2]))
    commits.append(dict(id=f"{rng.getrandbits(28):07x}", title=title, files=files,
                        date=str(date(2025,1,3)+timedelta(days=i*2))))
Path("docs").mkdir(exist_ok=True)
Path("docs/index.html").write_text(render("pulse-studio", commits, demo=True), encoding="utf8")
