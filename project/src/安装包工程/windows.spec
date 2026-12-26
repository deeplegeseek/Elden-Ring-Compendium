from pathlib import Path
import os
root=Path(os.environ.get('RING_STAGE',Path(SPECPATH).parents[2]/'work/release101public')).resolve()
def build(name,script,console):
    a=Analysis([str(root/script)],pathex=[str(root)],binaries=[],datas=[],hiddenimports=[],excludes=[],optimize=0)
    pyz=PYZ(a.pure)
    exe=EXE(pyz,a.scripts,[],exclude_binaries=True,name=name,console=console,upx=False,icon=str(root/'elden_loot.ico'))
    return exe,a
gui,a=build('法环研习录','launcher.py',False)
server,b=build('RingDeskService','service.py',True)
dist=COLLECT(gui,server,a.binaries,b.binaries,a.datas,b.datas,strip=False,upx=False,name='RingDesk')
