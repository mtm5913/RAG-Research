#!/usr/bin/env python3
"""Bounded course-server checks. Keys remain in existing private server files.

--restart-check restarts only Fieldlight. --repeat-import upserts the existing
seven manifest IDs using the original importer in an isolated temporary folder.
Neither mode deletes data or changes another Compose project.
"""
import argparse
import base64
import hashlib
import json
import shlex
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SSH = ['ssh', '-i', '/Users/meganmcneal/.ssh/is373_digitalocean', '-o',
       'IdentitiesOnly=yes', '-o', 'BatchMode=yes', '-o',
       'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=10',
       'deploy@137.184.201.122']
REMOTE = r'''
import base64, contextlib, getpass, hashlib, io, json, os, runpy, stat
import subprocess, sys, tempfile, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

cfg=json.load(sys.stdin)
root=Path('/home/deploy/fieldlight')
release=Path((root/'staged-release').read_text().strip()).resolve()
assert release.parent == root/'releases'
key=(root/'secrets/qdrant_key').read_text().strip()
endpoint='https://b1ab0886-4597-47ce-9505-021378d92cf8.us-east-2-0.aws.cloud.qdrant.io:6333/collections/photography_expanded_v1'
def api(path, body=None):
    req=Request(endpoint+path, data=json.dumps(body).encode() if body is not None else None,
                headers={'api-key':key,'Content-Type':'application/json'})
    with urlopen(req,timeout=60) as response:
        return json.load(response)['result']
def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def snapshot():
    count=api('/points/count',{'exact':True})['count']
    data=api('/points/scroll',{'limit':100,'with_payload':True,'with_vector':True})
    assert data.get('next_page_offset') is None
    points=sorted(data['points'],key=lambda p:p['id'])
    assert count==7 and [p['id'] for p in points]==list(range(1,8))
    payloads=[{'id':p['id'],'payload':p['payload']} for p in points]
    return {'count':count,'point_ids':[p['id'] for p in points],
            'source_ids':[p['payload']['source_id'] for p in points],
            'payload_sha256':digest(payloads),'points_with_vectors_sha256':digest(points)}
def compose(*args):
    return subprocess.run(['docker','compose','--env-file','deployment.env',*args],cwd=release,
                          check=True,capture_output=True,text=True).stdout.strip()
def runtime():
    cid=compose('ps','-q','app')
    info=json.loads(subprocess.run(['docker','inspect',cid],check=True,capture_output=True,text=True).stdout)[0]
    return {'container_id':info['Id'][:12], 'started_at':info['State']['StartedAt'],
            'health':info['State'].get('Health',{}).get('Status'), 'image_id':info['Image'],
            'restart_count':info['RestartCount']}
def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
out={'utc':datetime.now(timezone.utc).isoformat(),'environment':'hosted course server + Qdrant Cloud',
     'mode':cfg['mode'],'release_directory':str(release),
     'deployed_files_sha256':{name:file_hash(release/name) for name in
                             ['app/server.py','scripts/ask-photography.py','.local-corpus.json']},
     'secret_file_modes':{name:oct(stat.S_IMODE((root/'secrets'/name).stat().st_mode))
                          for name in ['qdrant_key','groq_key']},
     'runtime_before':runtime(),'before':snapshot()}
if cfg['mode']=='restart-check':
    compose('restart','app')
    for _ in range(25):
        if runtime()['health']=='healthy':break
        time.sleep(1)
    out['runtime_after']=runtime()
    assert out['runtime_after']['health']=='healthy'
    assert out['runtime_before']['started_at'] != out['runtime_after']['started_at']
elif cfg['mode']=='repeat-import':
    with tempfile.TemporaryDirectory(prefix='fieldlight-import-check-') as folder:
        temp=Path(folder)
        for name,encoded in cfg['files'].items():
            assert name in ['scripts/import-expanded-photography.py','scripts/ask-photography.py','corpus/photography-expanded.json']
            target=temp/name; target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(base64.b64decode(encoded))
        original=getpass.getpass
        getpass.getpass=lambda *a,**kw:key
        capture=io.StringIO()
        try:
            with contextlib.redirect_stdout(capture):
                runpy.run_path(str(temp/'scripts/import-expanded-photography.py'),run_name='__main__')
        finally:getpass.getpass=original
        result=json.loads(capture.getvalue().splitlines()[-1])
        assert result['status']=='ok' and result['passages']==7
        out['import_result']=result
        out['activation_scope']='temporary verification folder only; deployed activation unchanged'
out['after']=snapshot()
out['same_payloads']=out['before']['payload_sha256']==out['after']['payload_sha256']
out['same_points_and_vectors']=out['before']['points_with_vectors_sha256']==out['after']['points_with_vectors_sha256']
assert out['same_payloads']
if cfg['mode']=='restart-check': assert out['same_points_and_vectors']
out['status']='passed'
print(json.dumps(out,indent=2))
'''

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--restart-check',action='store_true')
    mode.add_argument('--repeat-import',action='store_true')
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    selected='restart-check' if args.restart_check else 'repeat-import' if args.repeat_import else 'inspect'
    cfg={'mode':selected}
    if selected=='repeat-import':
        names=['scripts/import-expanded-photography.py','scripts/ask-photography.py','corpus/photography-expanded.json']
        cfg['files']={name:base64.b64encode((ROOT/name).read_bytes()).decode() for name in names}
    result=subprocess.run(SSH+['python3 -c '+shlex.quote(REMOTE)],input=json.dumps(cfg),capture_output=True,text=True,timeout=240)
    if result.returncode:
        raise SystemExit('Hosted verification failed. No credentials or raw diagnostics printed; inspect provider availability before retrying.')
    data=json.loads(result.stdout)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'status':data['status'],'mode':selected,'points':data['after']['count'],
                      'same_payloads':data['same_payloads'],'same_points_and_vectors':data['same_points_and_vectors'],
                      'record':str(args.output)}))

if __name__=='__main__':main()
