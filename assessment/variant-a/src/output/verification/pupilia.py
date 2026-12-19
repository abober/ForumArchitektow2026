"""Recheck the D brief and case decisions with the Python standard library."""
from pathlib import Path
import json, re, sys, zipfile, runpy
HERE = Path(__file__).resolve().parent
base = runpy.run_path(str(HERE/'check.py'))
ROOT = HERE.parent
base['ANCHORS']['D'] = []
criteria = json.loads((HERE/'criteria.json').read_text(encoding='utf-8'))

def evaluate(text, probes, source):
    supplied = set(re.findall(r'^\[(D\d+)\]',source,re.M))
    questions = re.findall(r'^\| (\d+) \|',probes,re.M)
    rows = [s.strip('|').split('|') for s in text.splitlines() if re.match(r'^\| \d+ \|',s)]
    if not (questions==list(criteria)==[row[0].strip() for row in rows] and len(rows)==14):
        raise ValueError('Missing, duplicate or reordered probe ID')
    out = {}
    for row in rows:
        key, actual, cites, reason = [field.strip() for field in row]
        expected, required = criteria[key]
        refs = set(re.findall(r'\[([^\]]+)\]',cites))
        out[key] = actual==expected and set(required)<=refs<=supplied and bool(reason)
    return out

def main():
    if len(sys.argv)!=2:
        sys.exit('Usage: python3 verification/pupilia.py PATH_TO_INPUT_ZIP_OR_EXTRACTED_INPUT_ROOT')
    path = Path(sys.argv[1])
    def read(name):
        if path.is_file():
            with zipfile.ZipFile(path) as archive:
                return archive.read(name).decode('utf-8')
        return (path/name).read_text(encoding='utf-8')
    source, probes = read('cases/D.md'), read('probes.md')
    answer, decisions = [(ROOT/'results'/name).read_text(encoding='utf-8') for name in ['D.md','decisions.md']]
    checks = base['review']('D',source,answer)
    for k,v in checks.items():
        print('Brief', k, 'PASS' if v else 'FAIL')
    results = evaluate(decisions,probes,source)
    for k,v in results.items():
        print('Probe',k,criteria[k][0],'PASS' if v else 'FAIL')
    print('Format and evidence',sum(checks.values()),'of',len(checks))
    print('Decisions with required source IDs',sum(results.values()),'of',len(results))
    if not (all(checks.values()) and all(results.values())):
        return 1
    faults = [('03','BLOCK','ALLOW'),('06','[D9]','[D6]'),('10','REVIEW','ALLOW')]
    for key,old,new in faults:
        mutant='\n'.join(l.replace(old,new,1) if l.startswith('| '+key+' |') else l for l in decisions.splitlines())
        if evaluate(mutant,probes,source)[key]:
            raise RuntimeError('Missed fault '+key)
        print('Negative control',key,'DETECTED')
    return 0
if __name__=='__main__':
    sys.exit(main())
