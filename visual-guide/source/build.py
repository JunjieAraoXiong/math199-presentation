"""Run python3 build.py from any working directory. Requires TeX Live and Poppler."""
from pathlib import Path
import sys,subprocess as sp,shutil,concurrent.futures,tempfile,re
src=Path(__file__).resolve().parent
stems=[('cutoff','membership'),('concentration','moving-error'),('geometry','fit'),('cancellation','spectrum'),('conditioning','distribution'),('forecast','information'),('mixing','inspection'),('overlap','barrier'),('arrivals','circle'),('boundary','duration')]
def build(i):
    folder=next(src.parent.glob(f'{i:02}-*'))
    with tempfile.TemporaryDirectory() as d:
        tmp=Path(d)
        for f in ['style.tex',f'{i:02}.tex']:shutil.copy(src/f,tmp/f)
        x=sp.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',f'{i:02}.tex'],cwd=d,stdout=sp.PIPE)
        if x.returncode:print(i,x.stdout.decode(errors='replace')[-880:]);return False
        for page,label in enumerate(stems[i],1):
            target=folder/(label+'.svg')
            sp.run(['pdftocairo','-svg','-f',str(page),'-l',str(page),str(tmp/f'{i:02}.pdf'),str(target)],check=True)
            svg=target.read_text()
            w,h=map(float,re.search('viewBox="0 0 ([0-9.]+) ([0-9.]+)"',svg).groups())
            if abs(w-481.89)>1 or abs(h-218.27)>1:print(i,label,'Check frame',w,h)
            target.write_text(re.sub('width="[^"]+pt" height="[^"]+pt"','width="1020" height="462"',svg,count=1))
        print(i,'done')
    return True
if __name__=='__main__':
    nums=list(map(int,sys.argv[1:])) or list(range(10))
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        if not all(list(pool.map(build,nums))):sys.exit(1)
