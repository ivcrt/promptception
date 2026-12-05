"""Run with python test_offline.py. No credentials or network."""
import json
from pathlib import Path
import hashlib
cells = json.loads(Path(__file__).with_name("Study2.ipynb").read_text(encoding="utf-8"))["cells"]
sources = ["".join(c["source"]) for c in cells if c["cell_type"]=="code"]
ns = {}
for i,s in enumerate(sources):
    exec(compile(s, f"cell{i}", "exec"),ns)
    ns["ACTION"]="test"
assert ns["VERSION"] == "768f5dcce6e9ca3f163538089143333d340312b61518e14cc84280e444705aed"
assert "73ac48e1c7ea89a6274b83fcbeec13c3d7875fa3d0203e5950fc5a27d2738695" == hashlib.sha256("".join(sources[2:-1]).encode()).hexdigest()

# Exercise the actual export path, including a read-only replay.
import tempfile, contextlib, io
import pandas as pd
import matplotlib
matplotlib.use("Agg")
def fake(model,p):
    return dict(model=model,text="SCORE: 9",stop="end_turn",
                usage=dict(input_tokens=20,output_tokens=10))
with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
    root=Path(tmp)
    ns.update(MODULE="H12",DEPTH3=False,FREEZE_REF="a"*40,REPS=2)
    for phase in ["pilot","full"]:
        ns["PHASE"]=phase
        ns["run"](root,fake)
        folder=root/"H12"/phase
        path=folder/"labels.csv"
        df=pd.read_csv(path,keep_default_na=False)
        df["value"]=["T00000000" if k=="tests" else "O" for k in df.kind]
        df.to_csv(path,index=False)
        ns["run"](root)
    assert (folder/"analysis.json").exists()
    assert (folder/"all_tasks.png").exists()
    assert not (folder.parent/"pilot"/"analysis.json").exists()
    ns["run"](root)
print("Pilot, full collection and replay passed.")

import numpy as np
rows=[dict(c="counter",d=5,t=t,failed=f) for f in (False,True) for t in ("math","code")]
z=ns["similarity"](rows,np.array([[1,0],[0,1],[1,0],[1,0]]))
assert z["pooled"]==z["S"]==1
rows=[dict(c=c,d=d,t=t,r=r,score=float(c!="nested_f1"),
           first=ns["announced_call"](c,d)) for c,d,t,r in ns["plan"]("H12","full",16)]
assert all(x["supported"] for x in ns["contrasts"](rows,"H12").values())
next(x for x in rows if x["c"]=="direct")["score"]=None
assert ns["contrasts"](rows,"H12")["H2"]=="not tested"
print("Synthetic contrasts and cosine checks passed.")
