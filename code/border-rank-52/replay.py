#!/usr/bin/env python3
"""Compile and execute every retained certificate from this directory alone."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time

HERE=Path(__file__).resolve().parent
SOURCES=['modular_certificate.cpp','integral_certificate.py','double_koszul_binary_independent.cpp','small_exact_controls.py','replay.py']

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def execute(name,command,results):
    started=datetime.now(timezone.utc).isoformat(); clock=time.perf_counter()
    run=subprocess.run([str(x) for x in command],capture_output=True,text=True,cwd=HERE)
    record={'name':name,'command':[str(x) for x in command],'started_utc':started,
            'finished_utc':datetime.now(timezone.utc).isoformat(),'elapsed_seconds':time.perf_counter()-clock,
            'exit_code':run.returncode,'stdout':run.stdout,'stderr':run.stderr}
    (results/(name+'_execution.json')).write_text(json.dumps(record,indent=2)+'\n')
    if run.returncode:
        print(run.stdout,run.stderr,file=sys.stderr)
        raise RuntimeError(f'{name} failed with status {run.returncode}')
    print(name,'PASS',round(record['elapsed_seconds'],3),'seconds',flush=True)
    return record


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--results',type=Path,default=HERE/'results')
    ap.add_argument('--jobs',type=int,default=2)
    ap.add_argument('--cxx',default='g++')
    args=ap.parse_args()
    if args.jobs<1:
        ap.error('--jobs must be positive')
    results=args.results.resolve(); results.mkdir(parents=True,exist_ok=True)
    manifest={'status':'RUNNING','python':platform.python_version(),'platform':platform.platform(),
              'source_sha256':{name:sha(HERE/name) for name in SOURCES},'commands':[]}
    path=results/'replay_manifest.json'
    path.write_text(json.dumps(manifest,indent=2)+'\n')
    with tempfile.TemporaryDirectory(prefix='a3_07_verifier_') as folder:
        work=Path(folder)
        execute('compiler_version',[args.cxx,'--version'],results)
        programs={}
        for name,source in [('modular','modular_certificate.cpp'),('independent','double_koszul_binary_independent.cpp')]:
            programs[name]=work/name
            cmd=[args.cxx,'-O3','-std=c++17',HERE/source,'-o',programs[name]]
            manifest['commands'].append(execute('compile_'+name,cmd,results))
        jobs=[]
        for prime,kind in [(2,'permanent'),(3,'determinant'),(3,'permanent')]:
            name=f'main52_mod{prime}_{kind}'
            jobs.append((name,[programs['modular'],str(prime),kind,'full',results/(name+'.json')]))
        for mode in ['pure','zero']:
            name='mod3_'+mode
            jobs.append((name,[programs['modular'],'3','permanent',mode,results/(name+'.json')]))
        for kind in ['determinant','permanent']:
            name='main44_'+kind
            jobs.append((name,[sys.executable,HERE/'integral_certificate.py',kind,results/(name+'.json')]))
        for mode in ['full','pure','zero']:
            name='independent_binary_'+mode
            jobs.append((name,[programs['independent'],mode,results/(name+'.json')]))
        jobs.append(('small_exact',[sys.executable,HERE/'small_exact_controls.py',results/'small_exact_results.json']))
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futures=[pool.submit(execute,name,cmd,results) for name,cmd in jobs]
            for future in futures:
                manifest['commands'].append(future.result())
    manifest['status']='PASS'
    manifest['result_sha256']={p.name:sha(p) for p in sorted(results.glob('*.json')) if p.name!='replay_manifest.json'}
    manifest['finished_utc']=datetime.now(timezone.utc).isoformat()
    path.write_text(json.dumps(manifest,indent=2)+'\n')
    print('All retained certificates PASS. Results:',results,flush=True)

if __name__=='__main__':
    main()
