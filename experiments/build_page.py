"""Build results/progress.html (the shareable progress and results page) from results/hanoi.csv."""

import csv
import json
import time
from pathlib import Path

from scoring import rescore

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"

# fixed order: colour follows the series
SERIES = [
    ("qwen3:4b", "True", "4B thinking"),
    ("qwen3:4b-instruct", "False", "4B instruct (no thinking)"),
    ("qwen3:8b", "True", "8B thinking on"),
    ("qwen3:8b", "False", "8B thinking off"),
]
DISKS = range(1, 9)
TARGET_TRIALS = 5


def summarise(rows):
    out = []
    for model, think, label in SERIES:
        cells = []
        for n in DISKS:
            at = [r for r in rows if (r["model"], r["think"], r["n"]) == (model, think, str(n))]
            if not at:
                cells.append(None)
                continue
            solved = sum(r["solved"] == "True" for r in at)
            cut = sum(r["solved"] != "True" and r["done_reason"] == "length" for r in at)
            cells.append({
                "runs": len(at),
                "solved": solved,
                "cut": cut,
                "wrong": len(at) - solved - cut,
                "tokens": round(sum(int(r["output_tokens"]) for r in at) / len(at)),
                "seconds": round(sum(float(r["seconds"]) for r in at) / len(at)),
            })
        out.append({"label": label, "model": model, "cells": cells})
    return out


def retries():
    path = RESULTS / "hanoi_retry.csv"
    if not path.exists():
        return []
    labels = {(m, t): label for m, t, label in SERIES}
    return [[labels[(r["model"], r["think"])], r["n"], r["trial"],
             "solved" if r["solved"] == "True" else "cut off" if r["done_reason"] == "length" else "wrong",
             r["output_tokens"], r["seconds"]] for r in rescore(list(csv.DictReader(open(path, newline=""))), "hanoi_retry")]


def replays():
    """Compact per-run move lists from results/export/moves.json (written by export_results.py)."""
    path = RESULTS / "export" / "moves.json"
    if not path.exists():
        return []
    labels = [label for _, _, label in SERIES]
    return [[labels.index(m["series"]), m["disks"], m["run_set"], m["trial"], m["outcome"], m["source"],
             m["moves"], m["legal_moves"], m["first_error"]] for m in json.loads(path.read_text(encoding="utf-8"))]


def main():
    path = RESULTS / "hanoi.csv"
    rows = rescore(list(csv.DictReader(open(path, newline=""))), "hanoi") if path.exists() else []
    log = RESULTS / "overnight.log"
    lines = log.read_text(encoding="utf-8", errors="replace").splitlines() if log.exists() else []
    notes_path = RESULTS / "page_notes.json"
    notes = json.loads(notes_path.read_text(encoding="utf-8")) if notes_path.exists() else {}
    data = {
        "built": time.strftime("%Y-%m-%d %H:%M"),
        "series": summarise(rows),
        "total": len(rows),
        "target": len(SERIES) * len(DISKS) * TARGET_TRIALS,
        "finished": any(l.endswith("ALL FINISHED") for l in lines),
        "retry": retries(),
        "replays": replays(),
        "log": lines[-12:],
        "status": notes.get("status", ""),
        "findings": notes.get("findings", []),
    }
    blob = json.dumps(data).replace("</", "<\\/")
    html = TEMPLATE.replace("__DATA__", blob)
    (RESULTS / "progress.html").write_text(html, encoding="utf-8")
    print(f"{data['total']}/{data['target']} runs")
    for s in data["series"]:
        print(f"{s['label']:28}", " ".join(
            f"n{n}:{c['solved']}/{c['runs']}" + (f"(cut {c['cut']})" if c["cut"] else "")
            for n, c in zip(DISKS, s["cells"]) if c))


TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tower of Hanoi Replication</title>
<style>
:root{--bg:#fff;--text:#191919;--muted:#666;--line:#e4e4e4;--card:#f7f7f7;--s0:#257de0;--s1:#f47230;--s2:#00b894;--s3:#f2a600}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme=light])){--bg:#191919;--text:#efefef;--muted:#9c9c9c;--line:#333;--card:#222;--s0:#338ced;--s1:#e76624;--s2:#00a888;--s3:#d28e05}}
:root[data-theme=dark]{--bg:#191919;--text:#efefef;--muted:#9c9c9c;--line:#333;--card:#222;--s0:#338ced;--s1:#e76624;--s2:#00a888;--s3:#d28e05}
body{margin:0;background:var(--bg);color:var(--text);font:15px/1.55 system-ui,sans-serif}
main{max-width:860px;margin:auto;padding:24px 16px 60px}
h1{font-size:22px;margin:0 0 4px}h2{font-size:17px;margin:26px 0 8px}
.muted{color:var(--muted)}
nav{display:flex;gap:4px;border-bottom:1px solid var(--line);margin:18px 0}
nav button{background:none;border:0;border-bottom:2px solid transparent;color:var(--muted);font:inherit;padding:8px 14px;cursor:pointer}
nav button[aria-selected=true]{color:var(--text);border-color:var(--s0)}
.bar{height:8px;background:var(--card);border-radius:4px;overflow:hidden}.bar i{display:block;height:100%;background:var(--s0)}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13px;font-variant-numeric:tabular-nums}
th,td{padding:6px 8px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}th:first-child,td:first-child{text-align:left}
.key{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px}
.legend{display:flex;flex-wrap:wrap;gap:14px;font-size:13px;margin:6px 0}
pre{background:var(--card);padding:12px;border-radius:6px;overflow-x:auto;font-size:12px}
svg{width:100%;height:auto;display:block}svg text{fill:var(--muted);font-size:12px}
#tip{position:fixed;pointer-events:none;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:6px 10px;font-size:12px;display:none;white-space:pre}
.controls{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0}
select,.controls button{font:inherit;font-size:13px;background:var(--card);color:var(--text);border:1px solid var(--line);border-radius:6px;padding:6px 10px}
.controls button{cursor:pointer}#step{width:100%}#movetext{font-variant-numeric:tabular-nums;min-height:3em;white-space:pre-line}
#board svg text.num{fill:#fff;font-weight:600}
li{margin:4px 0}table.dev td,table.dev th{white-space:normal;text-align:left;vertical-align:top;min-width:110px}code{font-size:13px}
</style></head><body><main>
<h1>Tower of Hanoi replication: small local models</h1>
<div class="muted">For the MSAI6320 presentation of <em>The Illusion of Thinking</em> (arXiv 2506.06941). Third-party puzzle code, not a reproduction of the paper's numbers. Snapshot built <span id="built"></span>.</div>
<nav role="tablist"></nav>
<section id="progress"><p id="status"></p><div class="bar"><i id="fill"></i></div><p class="muted" id="count"></p><h2>Runs per series</h2><div class="scroll"><table id="ptable"></table></div><h2>Latest log lines</h2><pre id="log"></pre></section>
<section id="results"><h2>How this differs from the original paper</h2><p>The main deviations (models, token cap, number of samples) are due to <strong>hardware limitations</strong>: a laptop with an RTX 3060 (6 GB) and 32 GB RAM. These results are a small-scale replication attempt and cannot confirm or refute the paper's numbers.</p><div class="scroll"><table class="dev"><tr><th>Aspect</th><th>Paper</th><th>This run</th><th>Reason</th></tr><tr><td>Models</td><td>Claude 3.7 Sonnet (thinking and non-thinking), DeepSeek-R1 and V3, o3-mini</td><td>Qwen3 4B, 4B instruct and 8B, run locally</td><td>Hardware limitation: 6 GB of GPU memory</td></tr><tr><td>Output token cap</td><td>64,000</td><td>12,000; some cut-off cases retried at 32,000</td><td>Hardware limitation: speed and memory</td></tr><tr><td>Samples per point</td><td>25</td><td>5 (8B: 3 first, then 5)</td><td>Hardware limitation: run time</td></tr><tr><td>Temperature</td><td>1.0</td><td>0.6</td><td>Not hardware: default kept from our run script</td></tr><tr><td>Puzzles</td><td>Tower of Hanoi, Checker Jumping, River Crossing, Blocks World</td><td>Tower of Hanoi only, 1 to 8 disks</td><td>Not hardware alone: presentation scope needs only a small demo</td></tr><tr><td>Code</td><td>No official code found</td><td>Third-party puzzle code; its Tower of Hanoi prompt wording matches the paper's appendix A.2.1 (apart from a typo and spacing)</td><td>Not hardware</td></tr><tr><td>Format filtering</td><td>Only samples following the requested format are analysed</td><td>Every run counted</td><td>Not hardware</td></tr><tr><td>Thinking vs non-thinking</td><td>Paired models</td><td>4B uses two separately trained models; only 8B uses one model with a switch</td><td>Model behaviour: qwen3:4b cannot turn thinking off</td></tr></table></div>
<h2>Findings</h2><ul id="findings"></ul>
<h2>Accuracy by number of disks</h2><div class="legend"></div><div id="acc"></div>
<h2>Average output tokens per run</h2><div id="tok"></div><p class="muted">Every run is capped at 12,000 output tokens.</p>
<h2>Solved / wrong / cut off</h2><div class="scroll"><table id="rtable"></table></div>
<h2>Retry of cut-off cases with a 32,000-token cap</h2><p class="muted">Only runs that hit the 12,000 cap, rerun with 32,000 output tokens and 40,960 context. Not mixed into the charts above.</p><div class="scroll"><table id="retry"></table></div>
<h2>Average seconds per run</h2><div class="scroll"><table id="stable"></table></div></section>
<section id="replay"><h2>Replay a run, move by move</h2><p class="muted">Replays the move list each model wrote. A replay stops at the first illegal move. There is no timing information per move.</p>
<div class="controls"><label>Model <select id="rs"></select></label><label>Disks <select id="rn"></select></label><label>Run <select id="rr"></select></label></div>
<p id="source"></p><div id="board"></div>
<input type="range" id="step" min="0" value="0" aria-label="Move number">
<div class="controls"><button id="prev">Back</button><button id="play">Play</button><button id="next">Forward</button><button id="reset">Restart</button><label>Speed <select id="speed"><option value="900">slow</option><option value="400" selected>normal</option><option value="120">fast</option><option value="30">very fast</option></select></label></div>
<p id="movetext"></p></section>
<section id="method"><h2>Setup</h2><ul>
<li>Laptop: RTX 3060 Laptop GPU (6 GB VRAM), 32 GB RAM, Windows 11. Ollama 0.40.21.</li>
<li>Server: flash attention on, 8-bit KV cache, one request at a time.</li>
<li>4B models fit fully on the GPU. <code>qwen3:8b</code> ran about 64% on the GPU, the rest in system RAM.</li>
<li>16,384 context, 12,000 output tokens, temperature 0.6, seed = trial number. 1 to 8 disks, target 5 trials.</li>
<li>Differences from the paper are listed on the Results tab.</li></ul>
<h2>Why there are two 4B models</h2><p><code>qwen3:4b</code> cannot switch thinking off: with <code>think=False</code> its reasoning simply appears in the answer. The non-thinking side therefore uses <code>qwen3:4b-instruct</code>, a separately trained model. <code>qwen3:8b</code> does honour the switch, so it is the same-weights comparison.</p>
<h2>Reading the numbers</h2><ul><li>Scoring: solved if the run script said so, or if an answer that was not cut off ends in a correct move list the script failed to read.</li><li>"Cut off" means the output hit the token limit before a correct answer. It is not the same as a wrong answer.</li><li>With 5 trials or fewer per point, one run moves accuracy by at least 20 points.</li><li>A solution needs 2^n &minus; 1 moves (255 at 8 disks).</li></ul></section>
</main><div id="tip"></div>
<script>
const D=__DATA__,N=[1,2,3,4,5,6,7,8],$=s=>document.querySelector(s),color=i=>`var(--s${i})`;
$('#built').textContent=D.built;
$('#status').textContent=D.status||(D.finished?'All phases finished.':'Run in progress.');
$('#fill').style.width=(100*D.total/D.target)+'%';
$('#count').textContent=`${D.total} of ${D.target} runs recorded`;
$('#log').textContent=D.log.join('\\n')||'No log yet.';
const names=['results','replay','method','progress'],nav=$('nav');
function show(t){names.forEach(n=>{$('#'+n).hidden=n!==t;$('#b-'+n).setAttribute('aria-selected',n===t)})}
names.forEach(n=>{const b=document.createElement('button');b.id='b-'+n;b.role='tab';b.textContent={progress:'Progress',results:'Results',replay:'Replay',method:'Method'}[n];b.onclick=()=>{show(n);history.replaceState(null,'','#'+n)};nav.append(b)});
const first=location.hash.slice(1);show(names.includes(first)?first:'results');
addEventListener('hashchange',()=>{const h=location.hash.slice(1);if(names.includes(h))show(h)});
function table(id,fmt){const head='<tr><th>Series</th>'+N.map(n=>`<th>${n} disk${n>1?'s':''}</th>`).join('')+'</tr>';
$(id).innerHTML=head+D.series.map((s,i)=>`<tr><td><span class="key" style="background:${color(i)}"></span>${s.label}</td>`+s.cells.map(c=>`<td>${c?fmt(c):'&ndash;'}</td>`).join('')+'</tr>').join('')}
table('#ptable',c=>c.runs+'/5');table('#rtable',c=>`${c.solved} / ${c.wrong} / ${c.cut}`);table('#stable',c=>c.seconds);
$('#retry').innerHTML='<tr><th>Series</th><th>Disks</th><th>Trial</th><th>Outcome</th><th>Output tokens</th><th>Seconds</th></tr>'+(D.retry.length?D.retry.map(r=>'<tr>'+r.map(v=>`<td>${v}</td>`).join('')+'</tr>').join(''):'<tr><td colspan="6">No retries run yet.</td></tr>');
$('#findings').innerHTML='';(D.findings.length?D.findings:['No findings written yet.']).forEach(f=>{const li=document.createElement('li');li.textContent=f;$('#findings').append(li)});
$('.legend').innerHTML=D.series.map((s,i)=>`<span><span class="key" style="background:${color(i)}"></span>${s.label}</span>`).join('');
function chart(id,val,max,fmt){const W=800,H=280,L=52,R=14,T=10,B=36,x=n=>L+(n-1)*(W-L-R)/7,y=v=>T+(1-v/max)*(H-T-B);let g='';
for(let k=0;k<=4;k++){const v=max*k/4;g+=`<line x1="${L}" x2="${W-R}" y1="${y(v)}" y2="${y(v)}" stroke="var(--line)"/><text x="${L-8}" y="${y(v)+4}" text-anchor="end">${fmt(v)}</text>`}
N.forEach(n=>g+=`<text x="${x(n)}" y="${H-18}" text-anchor="middle">${n}</text>`);g+=`<text x="${(W+L)/2}" y="${H-2}" text-anchor="middle">disks</text>`;
D.series.forEach((s,i)=>{const p=s.cells.map((c,j)=>c&&[x(j+1)+(i-1.5)*3,y(val(c))]);let d='',pen=false;p.forEach(q=>{if(!q){pen=false;return}d+=(pen?'L':'M')+q;pen=true});
g+=`<path d="${d}" fill="none" stroke="${color(i)}" stroke-width="2"/>`;p.forEach((q,j)=>{if(q)g+=`<circle cx="${q[0]}" cy="${q[1]}" r="4.5" fill="${color(i)}" stroke="var(--bg)" stroke-width="1.5"/>`})});
N.forEach(n=>g+=`<rect data-n="${n}" x="${x(n)-40}" y="${T}" width="80" height="${H-T-B}" fill="transparent"/>`);
$(id).innerHTML=`<svg viewBox="0 0 ${W} ${H}" role="img">${g}</svg>`;
$(id).querySelectorAll('rect').forEach(r=>{r.onmousemove=e=>{const n=+r.dataset.n,t=$('#tip');t.textContent=`${n} disks\\n`+D.series.map(s=>{const c=s.cells[n-1];return `${s.label}: ${c?fmt(val(c))+' ('+c.runs+' runs)':'no data'}`}).join('\\n');t.style.display='block';t.style.left=Math.min(e.clientX+14,innerWidth-260)+'px';t.style.top=e.clientY+14+'px'};r.onmouseleave=()=>$('#tip').style.display='none'})}
chart('#acc',c=>c.solved/c.runs,1,v=>Math.round(v*100)+'%');
chart('#tok',c=>c.tokens,12000,v=>Math.round(v).toLocaleString('en-US'));
const SOURCES={answer:"Moves from the model's final answer.",answer_unfinished:"Unfinished list: the answer was cut off by the token cap.",thinking_draft:"Draft found only in the model's reasoning. This is NOT an answer it gave.",none:"No move list found in this run."};
let run=null,k=0,timer=null;
const opt=(v,t)=>`<option value="${v}">${t}</option>`;
$('#rs').innerHTML=D.series.map((s,i)=>opt(i,s.label)).join('');$('#rn').innerHTML=N.map(n=>opt(n,n)).join('');$('#rs').value=2;$('#rn').value=4;
const matches=()=>D.replays.filter(r=>r[0]==$('#rs').value&&r[1]==$('#rn').value);
function runs(){$('#rr').innerHTML=matches().map((r,i)=>opt(i,`${r[2]==='retry'?'retry (32k cap), ':''}trial ${r[3]}: ${r[4].replace('_',' ')}`)).join('');pick()}
function pick(){stop();run=matches()[+$('#rr').value]||null;k=0;
$('#source').textContent=run?SOURCES[run[5]]:'No runs recorded for this choice.';
$('#step').max=run?run[7]+(run[8]?1:0):0;draw()}
function draw(){if(!run){$('#board').innerHTML='';$('#movetext').textContent='';return}
const [s,n,,,outcome,,moves,legal,error]=run,pegs=[[],[],[]];for(let d=n;d;d--)pegs[0].push(d);
for(let i=0;i<Math.min(k,legal);i++){const [,a,b]=moves[i];pegs[b].push(pegs[a].pop())}
const bad=error&&k>legal,W=720,H=230,base=200,h=18;let g=`<line x1="10" x2="710" y1="${base}" y2="${base}" stroke="var(--line)" stroke-width="4"/>`;
pegs.forEach((p,i)=>{const cx=120+i*240;g+=`<line x1="${cx}" x2="${cx}" y1="30" y2="${base}" stroke="var(--line)" stroke-width="6"/><text x="${cx}" y="${base+20}" text-anchor="middle">peg ${i}</text>`;
p.forEach((d,j)=>{const w=40+d*22,y=base-(j+1)*(h+1);g+=`<rect x="${cx-w/2}" y="${y}" width="${w}" height="${h}" rx="4" fill="${color(s)}"/><text class="num" x="${cx}" y="${y+13}" text-anchor="middle">${d}</text>`})});
$('#board').innerHTML=`<svg viewBox="0 0 ${W} ${H}" role="img">${g}</svg>`;$('#step').value=k;
const say=m=>`disk ${m[0]} from peg ${m[1]} to peg ${m[2]}`,lines=[`Move ${Math.min(k,legal)} of ${moves.length} written (a shortest solution needs ${2**n-1}).`];
if(bad)lines.push(`ILLEGAL move ${legal+1}: ${say(moves[legal])}. Reason: ${error}.`);else if(k)lines.push(`Last: ${say(moves[k-1])}.`);
if(k==+$('#step').max)lines.push(error?'Replay stops at the illegal move.':pegs[2].length===n?'Goal reached.':'The list ends before the goal is reached.');
$('#movetext').textContent=lines.join('\\n')}
function stop(){clearInterval(timer);timer=null;$('#play').textContent='Play'}
function go(d){k=Math.max(0,Math.min(+$('#step').max,k+d));draw()}
$('#play').onclick=()=>{if(timer)return stop();if(k>=+$('#step').max)k=0;$('#play').textContent='Pause';timer=setInterval(()=>{go(1);if(k>=+$('#step').max)stop()},+$('#speed').value)};
$('#speed').onchange=()=>{if(timer){stop();$('#play').click()}};
$('#prev').onclick=()=>{stop();go(-1)};$('#next').onclick=()=>{stop();go(1)};$('#reset').onclick=()=>{stop();k=0;draw()};
$('#step').oninput=e=>{stop();k=+e.target.value;draw()};
$('#rs').onchange=runs;$('#rn').onchange=runs;$('#rr').onchange=pick;runs();
</script></body></html>
"""


if __name__ == "__main__":
    main()
