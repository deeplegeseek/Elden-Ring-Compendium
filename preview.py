"""Local, read-only preview of the catalog and combat pages."""
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import webbrowser

SITE=Path(__file__).resolve().parent/'project/src/site'

class Preview(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,directory=str(SITE),**kwargs)
    def translate_path(self,path):
        return super().translate_path(path.replace('/book/','/',1))

if __name__=='__main__':
    with ThreadingHTTPServer(('127.0.0.1',8765),Preview) as server:
        url='http://127.0.0.1:8765/book/index.html'
        print(url,flush=True)
        webbrowser.open(url)
        server.serve_forever()
