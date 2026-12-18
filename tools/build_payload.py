"""Build a bounded compressed sector patch from the user's local disc files."""
import argparse,hashlib,json,struct,zlib
from pathlib import Path
MAGIC=b'SSGKRP09'
SECTOR=2352

def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def build(source,target,source2,target2,cue,output):
    source,target,source2,target2,cue,output=map(Path,(source,target,source2,target2,cue,output))
    assert source.stat().st_size==target.stat().st_size and source.stat().st_size%SECTOR==0
    rows=[];active=None;changed=0
    with source.open('rb') as a,target.open('rb') as b:
        offset=0
        while before:=a.read(SECTOR):
            after=b.read(SECTOR);assert len(before)==len(after)==SECTOR
            if before!=after:
                changed+=1
                if active is None:active=[offset,bytearray()]
                active[1].extend(after)
            elif active is not None:rows.append(active);active=None
            offset+=SECTOR
        if active is not None:rows.append(active)
        assert not b.read(1)
    raw=bytearray(MAGIC+struct.pack('>I',len(rows)))
    for offset,data in rows:raw.extend(struct.pack('>QI',offset,len(data)));raw.extend(data)
    compressed=zlib.compress(bytes(raw),9);output.mkdir(parents=True,exist_ok=True)
    (output/'sectors.bin.z').write_bytes(compressed)
    tracks=[dict(source_name=a.name,source_bytes=a.stat().st_size,source_sha256=sha(a),target_name=b.name,target_bytes=b.stat().st_size,target_sha256=sha(b)) for a,b in [(source,target),(source2,target2)]]
    assert tracks[1]['source_sha256']==tracks[1]['target_sha256'],'Track2 must remain unchanged'
    cue_bytes=cue.read_bytes()
    manifest=dict(version='V1.1-R2',game='Mobile Suit Gundam (Japan)',platform='Sega Saturn',disc_id='T-13303G V1.000',
        sector_bytes=SECTOR,tracks=tracks,cue=dict(name=cue.name,text=cue_bytes.decode('utf-8'),sha256=hashlib.sha256(cue_bytes).hexdigest()),
        patch=dict(file='sectors.bin.z',ranges=len(rows),changed_sectors=changed,bytes=len(compressed),sha256=hashlib.sha256(compressed).hexdigest(),uncompressed_bytes=len(raw),uncompressed_sha256=hashlib.sha256(raw).hexdigest()))
    (output/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(ranges=len(rows),changed_sectors=changed,compressed_bytes=len(compressed),target_sha256=tracks[0]['target_sha256'])));return manifest

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ['source','target','source2','target2','cue','output']:p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();build(a.source,a.target,a.source2,a.target2,a.cue,a.output)
