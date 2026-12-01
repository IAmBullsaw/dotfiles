#!/usr/bin/env python3
"""render.py - draw a Mermaid diagram with Kiro CLI's own chat renderer.

Usage:
  render.py FILE.mmd [--width N]     # N = columns available, default 120
  render.py - [--width N] < FILE     # read the diagram from stdin

Prints the diagram exactly as Kiro chat draws it, then one status line on stderr:
  ok width=76 lines=58
Exit 0 when it renders, 1 when Kiro would show the source instead (the reason is printed,
e.g. tooWide or unsupported), 2 when the renderer cannot be found in this Kiro version.

How: Kiro's TUI is one bundled file, ~/.local/share/kiro-cli/tui.js. The script copies it to
a temp file, replaces the call that starts the TUI with a call to the diagram renderer, runs
the copy with Kiro's bundled bun, and deletes it. The bundle is minified, so the functions
are found by the shape of their code, not by name. Nothing in the Kiro install is changed.
"""
import argparse
import os
import re
import subprocess
import sys
import tempfile

KIRO = os.path.expanduser("~/.local/share/kiro-cli")
TUI = os.path.join(KIRO, "tui.js")
BUN = os.path.join(KIRO, "bun")

# The renderer entry: function X(e,t){let n="unknown";try{let r=Number.isFinite(t.maxWidth)...
RENDER = re.compile(r'function (\w+)\(e,t\)\{let n="unknown";try\{let r=Number\.isFinite\(t\.maxWidth\)')
# Lazy module inits: var X=Y(()=>{...}). The renderer needs the init that builds the diagram
# type table and the init that wraps the renderer.
INIT_TYPES = re.compile(r'var (\w+)=\w+\(\(\)=>\{[\w$();]*\w+=\{graph:\w+,flowchart:')
def init_wrap(render):
    """The init that wraps the renderer: var X=Y(()=>{...;W=Z((e,t)=>RENDER(e,{maxWidth:t})"""
    return re.compile(r'var (\w+)=\w+\(\(\)=>\{[\w$();]*[\w$]+=\w+\(\(e,t\)=>'
                      + re.escape(render) + r'\(e,\{maxWidth:t\}\)')
# The last statement of the bundle starts the TUI: var X=Y();})
MAIN = re.compile(r'var \w+=\w+\(\);\}\)\s*$')

PROBE = r'''{inits};
(()=>{{const __src=require("fs").readFileSync(process.env.KCD_SRC,"utf8");
const __r={render}(__src,{{maxWidth:+process.env.KCD_WIDTH}});
if(!__r.ok){{console.error("fail "+__r.error.kind+": "+__r.error.reason);process.exit(1);}}
const __out=__r.lines.map(l=>Array.isArray(l)?l.map(s=>s.text).join(""):String(l));
console.log(__out.join("\n"));
console.error("ok width="+__r.width+" lines="+__out.length);}})();
}})'''


def build_probe(bundle):
    render = RENDER.search(bundle)
    types = INIT_TYPES.search(bundle)
    main = MAIN.search(bundle)
    if not (render and types and main):
        missing = [n for n, m in (("renderer", render), ("type table", types), ("main call", main)) if not m]
        raise LookupError("not found in tui.js: " + ", ".join(missing))
    name = render.group(1)
    wrap = init_wrap(name).search(bundle)
    inits = ";".join(f"{m.group(1)}()" for m in (types, wrap) if m)
    return bundle[: main.start()] + PROBE.format(inits=inits, render=name)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="Mermaid source file, or - for stdin")
    ap.add_argument("--width", type=int, default=120, help="columns available (default 120)")
    args = ap.parse_args()

    source = sys.stdin.read() if args.file == "-" else open(args.file, encoding="utf-8").read()
    source = re.sub(r"^\s*```mermaid\s*\n|\n\s*```\s*$", "", source.strip()) + "\n"

    if not (os.path.exists(TUI) and os.path.exists(BUN)):
        print(f"Kiro TUI not found at {KIRO}", file=sys.stderr)
        return 2
    try:
        probe = build_probe(open(TUI, encoding="utf-8").read())
    except LookupError as e:
        print(f"{e}. This Kiro version may have changed the renderer.", file=sys.stderr)
        return 2

    with tempfile.TemporaryDirectory(prefix="kcd-") as tmp:
        js = os.path.join(tmp, "probe.js")
        src = os.path.join(tmp, "diagram.mmd")
        open(js, "w", encoding="utf-8").write(probe)
        open(src, "w", encoding="utf-8").write(source)
        env = dict(os.environ, KCD_SRC=src, KCD_WIDTH=str(args.width))
        try:
            res = subprocess.run([BUN, js], env=env, timeout=60)
        except subprocess.TimeoutExpired:
            print("renderer timed out after 60 s", file=sys.stderr)
            return 2
    return 0 if res.returncode == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
