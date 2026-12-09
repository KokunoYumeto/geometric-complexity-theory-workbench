#!/usr/bin/env python3
"""Inventory/syntax audit of the supplied long draft; not part of theorem replay.

Usage: audit_original_dependencies.py input_item_dir runtime_dir report.json
Unchanged source extraction stays in runtime_dir, never in the deliverable.
This verifies source presence/syntax, not the residual programs' conclusions.
"""
import ast,csv,hashlib,importlib.util,json,re,subprocess,sys
from pathlib import Path

def digest(b):return hashlib.sha256(b).hexdigest()

def main():
    src,work,output=map(Path,sys.argv[1:])
    work.mkdir(parents=True,exist_ok=True)
    files=[]
    for row in csv.DictReader((src/'FILES.tsv').open(),delimiter='\t'):
        rel=Path(row['path_in_package']).relative_to('ITEMS/A3-07')
        path=src/rel;raw=path.read_bytes()
        assert len(raw)==int(row['bytes']) and digest(raw)==row['sha256']
        files.append({'path':str(rel),'bytes':len(raw),'sha256':digest(raw)})
    tex=src/'SER_COMPLEXITY_II_ALGEBRAIC_P01_border.tex'
    listings=re.findall(r'\\begin\{lstlisting\}\[language=Python\](.*?)\\end\{lstlisting\}',tex.read_text(),re.S)
    names=['exact_linear','det10_module','reconstruct_flags','projected_maps','projected_pencils','continue_rational','generic_flags','complete_generic','check_upper19','verify_determinant10']
    assert len(listings)==len(names)==10
    extracted=[]
    for name,text in zip(names,listings):
        data=text.lstrip('\n');p=work/(name+'.py');p.write_text(data)
        compile(data,str(p),'exec')
        extracted.append({'module':name,'sha256':digest(data.encode()),'lines':len(data.splitlines())})
    # The profile exporter is supplied under the paper-prefixed filename.
    alias=src/'SER_COMPLEXITY_II_ALGEBRAIC_P01_profiles.py'
    (work/'publication_profiles.py').write_bytes(alias.read_bytes())
    py=list(src.rglob('*.py'))
    cpp=list(src.rglob('*.cpp'))
    available={p.stem for p in py}|set(names)|{'publication_profiles'}
    imports={};syntax=[]
    for path in py:
        data=path.read_text();compile(data,str(path),'exec');tree=ast.parse(data)
        seen=set()
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):seen.update(x.name.split('.')[0] for x in node.names)
            elif isinstance(node,ast.ImportFrom) and node.module:seen.add(node.module.split('.')[0])
        imports[str(path.relative_to(src))]=sorted(seen)
        syntax.append(str(path.relative_to(src)))
    external=sorted(set().union(*(set(x) for x in imports.values()))-available)
    missing=[name for name in external if importlib.util.find_spec(name) is None]
    assert not missing,missing
    compiles=[]
    for path in cpp:
        cmd=['g++','-std=c++20','-fsyntax-only',str(path)]
        r=subprocess.run(cmd,capture_output=True,text=True)
        compiles.append({'source':str(path.relative_to(src)),'command':cmd,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr})
        assert r.returncode==0,(path,r.stderr)
    result={'status':'PASS_SOURCE_AND_SYNTAX_ONLY','manifest_files_checked':len(files),
            'python_sources_compiled_without_execution':len(py),'cpp_sources_syntax_checked':len(cpp),
            'files':files,'embedded_sources_extracted':extracted,'module_alias':{'publication_profiles':str(alias.relative_to(src))},
            'imports':imports,'external_modules_available':external,'cpp_results':compiles,
            'scope':'No residual orbit, profile, flag, pencil, or generic-fiber calculation is certified by this syntax audit.'}
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('files','imports','cpp_results','embedded_sources_extracted')},indent=2))

if __name__=='__main__':main()
