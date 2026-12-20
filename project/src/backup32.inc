        def snapshots(self):
            folder=ROOT/'RingDesk'/'Backups3'
            folder.mkdir(parents=True,exist_ok=True)
            entries=sorted(folder.glob('snapshot-*.json'),reverse=True)[:16]
            q=urlsplit(self.path).query
            if q:
                item=next((f for f in entries if f.name==q),None)
                if not item:return self.send_error(404)
                return self.send_bytes(200,item.read_bytes(),'application/json')
            self.send_bytes(200,json.dumps([x.name for x in entries]).encode(),'application/json')

        def do_POST(self):
            import datetime, tempfile
            host=self.headers.get('Host')
            if self.path!='/desk-snapshots' or host!=f"127.0.0.1:{self.server.server_port}" or self.headers.get('Origin')!='http://'+host or self.headers.get('Content-Type')!='application/json':
                return self.send_error(403)
            try:
                size=int(self.headers.get('Content-Length','0'))
                if not 1<=size<=4194304:return self.send_error(413)
                body=self.rfile.read(size)
                obj=json.loads(body)
                if obj.get('schemaVersion')!=32 or not isinstance(obj.get('state'),dict):return self.send_error(400)
                folder=ROOT/'RingDesk'/'Backups3'
                folder.mkdir(parents=True,exist_ok=True)
                stamp=datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
                with tempfile.NamedTemporaryFile(dir=folder,delete=False) as handle:
                    handle.write(body)
                Path(handle.name).replace(folder/f'snapshot-{stamp}-{self.server.server_port}.json')
                for old in sorted(folder.glob('snapshot-*.json'),reverse=True)[16:]:
                    old.unlink(missing_ok=True)
                self.send_bytes(200,b'ok','text/plain')
            except (OSError,ValueError,AttributeError,RecursionError):
                self.send_error(400)

