#!/usr/bin/env python3
"""Compare authorized source snapshots; no network and no workflow classification."""
import argparse
import hashlib
import json
import os
import sys
import tempfile
import unicodedata
from pathlib import Path

def normalized(content):
    content=unicodedata.normalize('NFC',content).replace('\r\n','\n').replace('\r','\n')
    return '\n'.join(line.rstrip() for line in content.split('\n')).strip()

def compare(sources,state):
    if not isinstance(state,dict) or state.get('schema')!=1 or not isinstance(state.get('sources'),dict):
        raise ValueError('STATE_INVALID')
    if not isinstance(sources,list):raise ValueError('SOURCES_INVALID')
    seen=set();result=[];updated={'schema':1,'sources':dict(state['sources'])}
    for source in sources:
        if not isinstance(source,dict) or not isinstance(source.get('id'),str) or not source['id']:
            raise ValueError('SOURCE_ID_INVALID')
        key=source['id']
        if key in seen:raise ValueError('SOURCE_ID_DUPLICATE')
        seen.add(key)
        previous=state['sources'].get(key)
        if source.get('status')!='ok' or not isinstance(source.get('content'),str):
            result.append({'id':key,'status':'UNAVAILABLE','previous_retained':previous is not None})
            continue
        if previous is not None and (not isinstance(previous,dict) or not isinstance(previous.get('sha256'),str)):
            raise ValueError('STATE_ENTRY_INVALID')
        digest=hashlib.sha256(normalized(source['content']).encode('utf-8')).hexdigest()
        status='BASELINE' if previous is None else 'UNCHANGED' if previous.get('sha256')==digest else 'CHANGED'
        result.append({'id':key,'status':status,'sha256':digest,'needs_impact_assessment':status=='CHANGED'})
        updated['sources'][key]={'sha256':digest,'url':source.get('url',key),'read_at':source.get('read_at'),'last_edited_at':source.get('last_edited_at')}
    return {'sources':result,'workflow_release_decision':'REQUIRES_SEMANTIC_ASSESSMENT'},updated

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);parser.add_argument('--state',required=True);parser.add_argument('--commit',action='store_true')
    args=parser.parse_args();path=Path(args.state)
    try:
        payload=json.loads(Path(args.input).read_text(encoding='utf-8'))
        state=json.loads(path.read_text(encoding='utf-8')) if path.exists() else {'schema':1,'sources':{}}
        result,updated=compare(payload.get('sources'),state)
        if args.commit:
            path.parent.mkdir(parents=True,exist_ok=True)
            fd,temp=tempfile.mkstemp(prefix=path.name+'.',dir=path.parent)
            try:
                with os.fdopen(fd,'w',encoding='utf-8') as stream:json.dump(updated,stream,ensure_ascii=False,indent=2)
                os.replace(temp,path)
            finally:
                if os.path.exists(temp):os.unlink(temp)
        print(json.dumps(result,ensure_ascii=False))
        return 1 if any(s['status']=='UNAVAILABLE' for s in result['sources']) else 0
    except (ValueError,OSError,TypeError,AttributeError) as error:
        print(json.dumps({'error':str(error),'state_written':False},ensure_ascii=False));return 2

if __name__=='__main__':sys.exit(main())
