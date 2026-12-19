"""Generate an offline change map from Git history."""
import argparse
import json
from pathlib import Path
import subprocess


def history(repo, limit=500):
    cmd = ["git", "-C", str(repo), "log", "--no-show-signature", "--topo-order", "--no-merges", "--no-renames",
           "--no-ext-diff", "--no-textconv", "--numstat", "-z",
           "--format=%x00%h%x00%cs%x00%s", f"-{limit}", "HEAD", "--"]
    tokens = iter(subprocess.check_output(cmd).decode("utf8", "replace").split("\0"))
    commits = []
    for token in tokens:
        if not token:
            key = next(tokens, None)
            if key is None:
                break
            commits.append(dict(id=key, date=next(tokens), title=next(tokens), files=[]))
        else:
            added, removed, path = token.lstrip("\n").split("\t", 2)
            commits[-1]["files"].append([path, *[int(n) if n != "-" else 0
                                                 for n in (added, removed)]])
    if not commits:
        raise ValueError("No non-merge commits found")
    return commits[::-1]


def render(name, commits, demo=False):
    data = json.dumps(dict(name=name, commits=commits, demo=demo)).replace("<", "\\u003c")
    template = Path(__file__).with_name("map.html").read_text(encoding="utf8")
    script = Path(__file__).with_name("analyze.js").read_text(encoding="utf8")
    return template.replace("/*ENGINE*/", script).replace("/*DATA*/", data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, nargs="?", default=Path.cwd())
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("-o", type=Path, default=Path("strata-report.html"))
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("Use a positive limit")
    try:
        page = render(args.repo.resolve().name, history(args.repo, args.limit))
        with args.o.open("x", encoding="utf8") as out:
            out.write(page)
        print(args.o.resolve().as_uri())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


