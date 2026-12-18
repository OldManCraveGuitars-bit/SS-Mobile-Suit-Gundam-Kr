"""Build on Windows: python -m pip install pyinstaller; python tools/build_exe.py."""
import subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
if __name__=='__main__':
    command=[sys.executable,'-m','PyInstaller','--noconfirm','--clean','--onefile','--windowed',
        '--name','SS-Mobile-Suit-Gundam-Kr-V1.1-R2-Patcher','--distpath',str(ROOT/'dist'),'--workpath',str(ROOT/'build'),
        '--specpath',str(ROOT/'build'),'--exclude-module','numpy','--exclude-module','PIL']
    for name in ['payload','licenses','docs/images/title.png','THIRD_PARTY_NOTICES.md']:
        p=Path(name);dest=str(p.parent) if p.suffix else name
        command+=['--add-data',str(ROOT/p)+';'+dest]
    command+=[str(ROOT/'patcher/patcher.py')]
    subprocess.run(command,cwd=ROOT,check=True)
