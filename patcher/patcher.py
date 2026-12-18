"""Windows standalone Korean patcher. Only changed sectors are embedded."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import queue
import re
import shutil
import struct
import sys
import tempfile
import threading
import zlib

VERSION = 'V1.1-R2'
MAGIC = b'SSGKRP09'
APP_NAME = '기동전사 건담 비공식 한글 패처 ' + VERSION
OUTPUT_FOLDER = 'Mobile Suit Gundam-Kr-' + VERSION
BASE = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parents[1]))
CHUNK = 4 * 1024 * 1024


class PatchError(Exception):
    pass


def digest(path: Path, progress=None, label='파일 확인') -> str:
    h = hashlib.sha256(); size = path.stat().st_size; done = 0
    with path.open('rb') as f:
        while data := f.read(CHUNK):
            h.update(data); done += len(data)
            if progress: progress(label, done, size)
    return h.hexdigest()


def write_json(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


class Patcher:
    def __init__(self, base: Path = BASE):
        self.base = Path(base)
        self.manifest = json.loads((self.base/'payload/manifest.json').read_text('utf-8'))
        if self.manifest['version'] != VERSION: raise PatchError('패치 버전이 일치하지 않습니다.')
        self.tracks = self.manifest['tracks']
        if len(self.tracks) != 2: raise PatchError('패치 트랙 정보가 올바르지 않습니다.')

    def payload(self):
        info = self.manifest['patch']; packed = (self.base/'payload'/info['file']).read_bytes()
        if hashlib.sha256(packed).hexdigest() != info['sha256']:
            raise PatchError('패치 데이터가 손상되었습니다. 패처를 다시 받아 주세요.')
        decoder = zlib.decompressobj()
        raw = decoder.decompress(packed, info['uncompressed_bytes'] + 1)
        if len(raw) != info['uncompressed_bytes'] or not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
            raise PatchError('패치 압축 데이터의 길이가 올바르지 않습니다.')
        if hashlib.sha256(raw).hexdigest() != info['uncompressed_sha256'] or raw[:8] != MAGIC:
            raise PatchError('패치 데이터 검증에 실패했습니다.')
        count = struct.unpack_from('>I', raw, 8)[0]; pos = 12; last = 0; rows = []
        if count != info['ranges'] or count > 100000: raise PatchError('패치 구간 정보가 올바르지 않습니다.')
        for _ in range(count):
            if pos + 12 > len(raw): raise PatchError('패치 구간 헤더가 잘렸습니다.')
            offset, size = struct.unpack_from('>QI', raw, pos); pos += 12
            if offset < last or size == 0 or offset + size > self.tracks[0]['target_bytes'] or pos + size > len(raw):
                raise PatchError('패치 구간이 디스크 범위를 벗어납니다.')
            rows.append((offset, raw[pos:pos+size])); pos += size; last = offset + size
        if pos != len(raw): raise PatchError('패치 데이터 뒤에 예상하지 못한 내용이 있습니다.')
        return rows

    def cue_tracks(self, path: Path):
        data = path.read_bytes(); text = None
        for encoding in ['utf-8-sig', 'cp932', 'cp949']:
            try: text = data.decode(encoding); break
            except UnicodeError: pass
        if text is None: raise PatchError('CUE 파일의 문자 인코딩을 읽을 수 없습니다.')
        files = []; tracks = []; indices = []; current = None
        for line in text.splitlines():
            m = re.fullmatch(r'\s*FILE\s+(?:"([^"]+)"|(.+?))\s+BINARY\s*', line, re.I)
            if m:
                current = len(files); files.append(path.parent/(m[1] or m[2])); continue
            m = re.fullmatch(r'\s*TRACK\s+(\d+)\s+(\S+)\s*', line, re.I)
            if m:
                tracks.append((int(m[1]), m[2].upper(), current)); indices.append({}); continue
            m = re.fullmatch(r'\s*INDEX\s+(\d+)\s+(\d\d:\d\d:\d\d)\s*', line, re.I)
            if m and indices: indices[-1][int(m[1])] = m[2]
        if tracks != [(1, 'MODE1/2352', 0), (2, 'AUDIO', 1)] or len(files) != 2:
            raise PatchError('일본판의 2트랙 BIN/CUE 덤프가 필요합니다. Track 1: MODE1/2352, Track 2: AUDIO.')
        if indices != [{1:'00:00:00'}, {0:'00:00:00', 1:'00:02:00'}]:
            raise PatchError('CUE 트랙 시작 위치가 지원하는 원본 덤프와 다릅니다.')
        return [p.resolve() for p in files]

    def resolve(self, source: Path):
        source = Path(source).expanduser().resolve()
        if not source.exists(): raise PatchError('선택한 원본 경로가 없습니다.')
        if source.is_file() and source.suffix.lower() == '.cue':
            paths = self.cue_tracks(source)
        else:
            directory = source if source.is_dir() else source.parent
            paths = []
            for i, track in enumerate(self.tracks):
                if i == 0 and source.is_file(): candidates = [source]
                else:
                    exact = directory/track['source_name']
                    candidates = [exact] if exact.is_file() else [p for p in directory.iterdir()
                        if p.is_file() and p.suffix.lower() == '.bin' and p.stat().st_size == track['source_bytes']]
                if len(candidates) != 1:
                    raise PatchError(f'Track {i+1} BIN을 하나로 확인할 수 없습니다. 두 트랙이 연결된 원본 CUE를 선택해 주세요.')
                paths.append(candidates[0].resolve())
        if paths[0] == paths[1]: raise PatchError('서로 다른 두 원본 트랙이 필요합니다.')
        for i, (path, track) in enumerate(zip(paths, self.tracks)):
            if not path.is_file(): raise PatchError(f'Track {i+1} 파일이 없습니다: {path.name}')
            if path.stat().st_size != track['source_bytes']:
                raise PatchError(f'Track {i+1} 크기가 다릅니다. 필요한 크기: {track["source_bytes"]:,}바이트.')
        return paths

    def validate(self, source: Path, progress=None):
        self.payload(); paths = self.resolve(source); result = []
        for i, (path, track) in enumerate(zip(paths, self.tracks)):
            actual = digest(path, progress, f'원본 Track {i+1} SHA-256 확인')
            if actual != track['source_sha256']:
                if actual == track['target_sha256'] and track['target_sha256'] != track['source_sha256']:
                    raise PatchError('이미 한글 패치가 적용된 디스크입니다. 일본판 원본을 선택해 주세요.')
                raise PatchError(f'Track {i+1} SHA-256이 지원하는 일본판과 다릅니다.\n필요: {track["source_sha256"]}\n선택: {actual}')
            result.append(dict(track=i+1, file=path.name, sha256=actual, bytes=path.stat().st_size))
        return paths, result

    def apply(self, source: Path, output: Path, progress=None):
        output = Path(output).expanduser().resolve()
        if output.exists(): raise PatchError('결과물 폴더가 이미 있습니다. 새 폴더 이름을 지정해 주세요.')
        paths, sources = self.validate(source, progress)
        parent = output.parent; ancestor = parent
        while not ancestor.exists(): ancestor = ancestor.parent
        required = sum(t['target_bytes'] for t in self.tracks) + 16*1024*1024
        if shutil.disk_usage(ancestor).free < required:
            raise PatchError(f'저장 공간이 부족합니다. 약 {required//1024//1024+1}MiB 이상의 여유 공간이 필요합니다.')
        parent.mkdir(parents=True, exist_ok=True)
        stage = Path(tempfile.mkdtemp(prefix='.ssgundam-v11-', dir=parent)).resolve()
        try:
            for i, (path, track) in enumerate(zip(paths, self.tracks)):
                h = hashlib.sha256(); done = 0
                with path.open('rb') as src, (stage/track['target_name']).open('xb') as dst:
                    while data := src.read(CHUNK):
                        h.update(data); dst.write(data); done += len(data)
                        if progress: progress(f'Track {i+1} 새 파일 작성', done, track['source_bytes'])
                    dst.flush(); os.fsync(dst.fileno())
                if h.hexdigest() != track['source_sha256']:
                    raise PatchError('원본 파일이 작업 중 바뀌었습니다. 원본을 확인해 주세요.')
            rows = self.payload()
            with (stage/self.tracks[0]['target_name']).open('r+b') as f:
                for i, (offset, data) in enumerate(rows):
                    f.seek(offset); f.write(data)
                    if progress: progress('한글 패치 적용', i+1, len(rows))
                f.flush(); os.fsync(f.fileno())
            outputs = []
            for i, track in enumerate(self.tracks):
                target = stage/track['target_name']; actual = digest(target, progress, f'완성 Track {i+1} SHA-256 확인')
                if actual != track['target_sha256'] or target.stat().st_size != track['target_bytes']:
                    raise PatchError('패치 결과의 SHA-256 검증에 실패했습니다.')
                outputs.append(dict(file=track['target_name'], sha256=actual, bytes=target.stat().st_size))
            cue = self.manifest['cue']; cue_bytes = cue['text'].encode('utf-8')
            if hashlib.sha256(cue_bytes).hexdigest() != cue['sha256']: raise PatchError('출력 CUE 데이터 검증에 실패했습니다.')
            (stage/cue['name']).write_bytes(cue_bytes)
            outputs.append(dict(file=cue['name'], sha256=cue['sha256'], bytes=len(cue_bytes)))
            result = dict(status='ok',version=VERSION,source_tracks=sources,output_files=outputs,original_files_preserved=True)
            write_json(stage/'patch-result.json', result)
            # Windows rename refuses an existing destination. Never replace it.
            if output.exists(): raise PatchError('작업 중 결과물 폴더가 생성되었습니다. 덮어쓰지 않고 중단합니다.')
            stage.rename(output)
            if progress: progress('완료', 1, 1)
            return {**result, 'output_directory':str(output), 'cue':str(output/cue['name'])}
        finally:
            if stage.exists():
                assert stage.parent == parent.resolve() and stage.name.startswith('.ssgundam-v11-')
                shutil.rmtree(stage)


def gui(patcher: Patcher, self_check: Path|None = None):
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except (AttributeError, OSError): pass
    root = tk.Tk(); root.title(APP_NAME); root.geometry('820x680'); root.minsize(780, 650)
    root.option_add('*Font', ('맑은 고딕', 10)); root.configure(bg='#f4f6f9')
    style=ttk.Style(root); style.theme_use('clam'); style.configure('TFrame',background='#f4f6f9')
    style.configure('TLabel',background='#f4f6f9'); style.configure('Header.TLabel',font=('맑은 고딕',19,'bold'))
    style.configure('Primary.TButton',font=('맑은 고딕',12,'bold'),padding=10)
    page=ttk.Frame(root,padding=20);page.pack(fill='both',expand=True)
    head=ttk.Frame(page);head.pack(fill='x',pady=(0,14))
    title_path=patcher.base/'docs/images/title.png'
    if title_path.exists():
        photo=tk.PhotoImage(file=str(title_path)); photo=photo.subsample(2) if photo.width()>240 or photo.height()>150 else photo
        root.title_photo=photo;ttk.Label(head,image=photo).pack(side='left',padx=(0,18))
    heading=ttk.Frame(head);heading.pack(side='left',fill='x',expand=True)
    ttk.Label(heading,text='기동전사 건담',style='Header.TLabel').pack(anchor='w')
    ttk.Label(heading,text='SEGA SATURN · 비공식 한글화 정식 버전 '+VERSION).pack(anchor='w',pady=(5,8))
    ttk.Label(heading,text='원본을 확인한 뒤 새 CUE/BIN을 만듭니다.\n완성 파일의 SHA-256까지 자동으로 검사합니다.',justify='left').pack(anchor='w')
    source=tk.StringVar();output=tk.StringVar();status=tk.StringVar(value='원본 CUE 또는 Track 1 BIN을 선택해 주세요.')
    controls=[];busy=False;events=queue.Queue()
    def select_source():
        p=filedialog.askopenfilename(title='일본판 원본 CUE 또는 Track 1 BIN 선택',filetypes=[('세턴 디스크','*.cue *.bin'),('모든 파일','*.*')])
        if p:source.set(p);output.set(str(Path(p).parent/OUTPUT_FOLDER))
    def select_output():
        p=filedialog.askdirectory(title='결과물을 저장할 상위 폴더 선택')
        if p:output.set(str(Path(p)/OUTPUT_FOLDER))
    for label,var,command in [('원본 CUE / Track 1 BIN',source,select_source),('새 결과물 폴더',output,select_output)]:
        ttk.Label(page,text=label).pack(anchor='w',pady=(7,3));row=ttk.Frame(page);row.pack(fill='x')
        entry=ttk.Entry(row,textvariable=var);entry.pack(side='left',fill='x',expand=True,ipady=4)
        button=ttk.Button(row,text='찾아보기',command=command);button.pack(side='left',padx=(8,0));controls.extend([entry,button])
    ttk.Label(page,text='Track 2 BIN도 원본 CUE에 연결된 위치에 있어야 합니다.\n새 디스크로 재부팅하세요. 이전 버전의 세이브스테이트는 사용하지 마세요.',wraplength=730).pack(anchor='w',pady=(12,10))
    bar=ttk.Progressbar(page,mode='determinate',maximum=100);bar.pack(fill='x',pady=5)
    ttk.Label(page,textvariable=status,wraplength=730).pack(anchor='w',pady=(3,10))
    log=tk.Text(page,height=4,wrap='word',state='disabled',background='white',relief='solid',borderwidth=1)
    log.pack(fill='both',expand=True)
    def append(text):log.configure(state='normal');log.insert('end',text+'\n');log.see('end');log.configure(state='disabled')
    def notices():
        window=tk.Toplevel(root);window.title('라이선스 및 배포 정보');window.geometry('760x520')
        text=tk.Text(window,wrap='word');scroll=ttk.Scrollbar(window,command=text.yview);text.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right',fill='y');text.pack(fill='both',expand=True)
        for p in [patcher.base/'THIRD_PARTY_NOTICES.md',*sorted((patcher.base/'licenses').glob('*.txt'))]:
            if p.exists():text.insert('end',p.name+'\n'+'='*55+'\n'+p.read_text('utf-8',errors='replace')+'\n\n')
        text.configure(state='disabled')
    def start():
        nonlocal busy
        if not source.get().strip() or not output.get().strip():messagebox.showerror(APP_NAME,'원본과 새 결과물 폴더를 선택해 주세요.');return
        busy=True
        source_path=Path(source.get());output_path=Path(output.get())
        for w in controls:w.configure(state='disabled')
        append('원본 확인 및 패치를 시작합니다.')
        def worker():
            try:events.put(('done',patcher.apply(source_path,output_path,lambda a,b,c:events.put(('progress',a,b,c)))))
            except Exception as error:events.put(('error',str(error)))
        threading.Thread(target=worker,daemon=True).start()
    buttons=ttk.Frame(page);buttons.pack(fill='x',pady=(12,0))
    ttk.Button(buttons,text='라이선스 / 정보',command=notices).pack(side='left')
    apply_button=ttk.Button(buttons,text='한글 패치 적용',command=start,style='Primary.TButton');apply_button.pack(side='right');controls.append(apply_button)
    def poll():
        nonlocal busy
        latest=None
        while not events.empty():
            event=events.get()
            if event[0]=='progress':latest=event;continue
            busy=False
            for w in controls:w.configure(state='normal')
            if event[0]=='done':
                result=event[1];status.set('완료 · 결과물 SHA-256 검증 통과');bar['value']=100
                append('완료: '+result['cue']);messagebox.showinfo(APP_NAME,'한글 패치가 완료되었습니다.\n\n'+result['cue'])
            else:status.set('중단 · '+event[1].splitlines()[0]);append(event[1]);messagebox.showerror(APP_NAME,event[1])
        if latest and busy:status.set(latest[1]);bar['value']=latest[2]*100/max(latest[3],1)
        root.after(100,poll)
    def close():
        if busy:messagebox.showinfo(APP_NAME,'새 디스크를 작성하고 있습니다. 완료 후 닫아 주세요.')
        else:root.destroy()
    root.protocol('WM_DELETE_WINDOW',close);root.after(100,poll)
    if self_check:
        root.update();assert apply_button.winfo_ismapped() and len(controls)==5 and root.winfo_width()>=740
        write_json(self_check,dict(status='ok',version=VERSION,gui_initialized=True,width=root.winfo_width(),height=root.winfo_height(),frozen=bool(getattr(sys,'frozen',False))))
        root.destroy();return
    root.mainloop()


def main():
    parser=argparse.ArgumentParser(description=APP_NAME)
    group=parser.add_mutually_exclusive_group();group.add_argument('--apply',action='store_true');group.add_argument('--check',action='store_true');group.add_argument('--info',action='store_true');group.add_argument('--ui-self-check',action='store_true')
    parser.add_argument('--source',type=Path);parser.add_argument('--output',type=Path);parser.add_argument('--report',type=Path)
    args=parser.parse_args();result=None;code=0
    try:
        patcher=Patcher()
        if args.info:patcher.payload();result=dict(status='ok',version=VERSION,manifest=patcher.manifest,frozen=bool(getattr(sys,'frozen',False)))
        elif args.apply or args.check:
            if not args.source:raise PatchError('--source가 필요합니다.')
            if args.apply:
                if not args.output:raise PatchError('--output이 필요합니다.')
                result=patcher.apply(args.source,args.output)
            else:_,sources=patcher.validate(args.source);result=dict(status='ok',version=VERSION,source_tracks=sources)
        else:
            if args.ui_self_check and not args.report:raise PatchError('--ui-self-check에는 --report가 필요합니다.')
            gui(patcher,args.report if args.ui_self_check else None);return 0
    except Exception as error:result=dict(status='error',version=VERSION,error=str(error));code=2
    if args.report:write_json(args.report,result)
    if sys.stdout:print(json.dumps(result,ensure_ascii=False,indent=2))
    return code

if __name__=='__main__':raise SystemExit(main())
