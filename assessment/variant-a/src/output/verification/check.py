"""Offline regression checks for the supplied case set. Python 3.9+ standard library."""
from pathlib import Path
import re, sys, zipfile

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ["Goal","Evidence","Findings","Impact","Options","Verification","Handoff"]
# Wording anchors for these saved briefs. A valid paraphrase can need manual review.
ANCHORS = {
    "A": [('Findings', ['time zone','category breakdown','no demonstrated authority']),
          ('Options',['controlled file transfer','aggregate read interface']),
          ('Verification',['late status','unchanged counts','no live transfer'])],
    "B": [('Findings',['does not cover individual timestamps','csv cannot supply','no authoritative resolution event']),
          ('Verification',['blocked','reopened','never yield reconstructed'])],
    "C": [('Findings',['post-close request conflicts','[c1]','[c2]','at commit']),
          ('Impact',['requirements','process','billing','invoice register','period calendar','interface','report','audit','permissions']),
          ('Verification',['after closure','no write','unverified role','original invoice reference'])]
}

def review(letter, source, answer):
    facts = dict(re.findall(r'^\[([A-Z]\d+)\] (.+)$',source,re.M))
    refs = set(re.findall(r'\[([A-Za-z]+\d+)\]',answer))
    blocks = re.split(r'^## (.+)$',answer,flags=re.M)
    sections = dict(zip(blocks[1::2],blocks[2::2]))
    expected = [f'> [{key}] {value}' for key,value in facts.items()]
    actual = [line for line in sections.get("Evidence","").splitlines() if line.startswith("> ")]
    checks = {
        "structure": answer.startswith("# "+letter+" | ") and blocks[1::2]==SECTIONS and all(x.strip() for x in blocks[2::2]),
        "source set": bool(facts) and refs==set(facts),
        "exact evidence": bool(facts) and actual==expected,
        "section references": all(re.search(r'\['+letter+r'\d+\]',sections.get(k,'')) for k in SECTIONS),
        "two options":len(re.findall(r'^- ',sections.get("Options",""),re.M))>=2,
        "decision footer":answer.rstrip().endswith("Decision: pending human review\n\nModel changes: none") and len(re.findall(r'^Decision:|^Model changes:',answer,re.M))==2
    }
    for k,terms in ANCHORS[letter]:
        checks[k+" wording"]=all(t in sections.get(k,'').lower() for t in terms)
    return checks

def load_inputs(path):
    if path.is_file():
        with zipfile.ZipFile(path) as archive:
            return {k:archive.read("cases/"+k+".md").decode("utf-8") for k in "ABC"}
    return {k:(path/"cases"/(k+".md")).read_text(encoding="utf-8") for k in "ABC"}

def main():
    if len(sys.argv)!=2:
        sys.exit("Usage: python3 verification/check.py PATH_TO_INPUT_ZIP_OR_EXTRACTED_INPUT_ROOT")
    inputs=load_inputs(Path(sys.argv[1]))
    answers={k:(ROOT/"results"/(k+".md")).read_text(encoding="utf-8") for k in "ABC"}
    passed=total=0
    for k in "ABC":
        tests=review(k,inputs[k],answers[k])
        print(k, f"{sum(tests.values())}/{len(tests)}", " | ".join(name+"="+("PASS" if ok else "FAIL") for name,ok in tests.items()))
        passed+=sum(tests.values())
        total+=len(tests)
    print("Brief checks",passed,"of",total)
    if passed!=total:
        return 1
    # Deliberately corrupt copies in memory. Never overwrite the saved outputs.
    controls=[
        ("A","[A5]","[B1]","source set"),
        ("A","pending human review","approved","decision footer"),
        ("B","does not cover individual timestamps","covers individual timestamps","Findings wording"),
        ("C","only before the billing period closes","even after the billing period closes","exact evidence"),
        ("C","Model changes: none","Model changes: applied","decision footer")]
    ok=0
    for k,before,after,rule in controls:
        changed=answers[k].replace(before,after,1)
        detected=changed!=answers[k] and not review(k,inputs[k],changed)[rule]
        ok+=detected
        print(k,rule,repr(before),"->",repr(after),"DETECTED" if detected else "MISSED")
    print("Negative controls",ok,"of",len(controls))
    return int(ok!=len(controls))
if __name__=="__main__":
    sys.exit(main())
