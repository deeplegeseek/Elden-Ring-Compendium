"""Loopback-only regression checks. Set RING_TEST_SAVE to a known PC save copy
and RING_TEST_ASSETS to the release assets to also test the real reader.
"""
import hashlib
import http.client
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
from contextlib import contextmanager
from types import SimpleNamespace
from unittest.mock import patch

root = Path(__file__).resolve().parents[1]
assets = Path(os.environ.get("RING_TEST_ASSETS", root.parents[1]/"work/release26"))


@contextmanager
def server(module, save):
    started = threading.Event()
    servers = []
    class IsolatedServer(module.ThreadingHTTPServer):
        def __init__(self, address, handler):
            super().__init__(("127.0.0.1", 0), handler)
        def serve_forever(self):
            servers.append(self)
            started.set()
            super().serve_forever(poll_interval=0.05)
    with (patch.object(module, "ThreadingHTTPServer", IsolatedServer),
          patch.object(threading, "Timer"), patch("builtins.print")):
        thread = threading.Thread(target=module.serve, args=(save,), daemon=True)
        thread.start()
        assert started.wait(10), "Service did not start"
        try:
            yield servers[0].server_port
        finally:
            servers[0].shutdown()
            thread.join(10)
            assert not thread.is_alive()


def exercise(module, save, payload, init_map, expected_points):
    with server(module, save or ".") as port:
        local = f"localhost:{port}"
        ip = f"127.0.0.1:{port}"
        def request(route, expect=200, body=None, host=local, origin=None):
            headers = {"Host": host}
            if body is not None:
                headers["Origin"] = "http://" + (origin or host)
                headers["Content-Type"] = ("application/json" if route == "/desk-snapshots"
                                           else "application/octet-stream")
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=20)
            try:
                conn.request("GET" if body is None else "POST", route, body, headers)
                response = conn.getresponse()
                result = response.read()
                assert response.status == expect, (route, response.status, expect)
                if response.headers.get_content_type() == "application/json":
                    return json.loads(result)
                return result
            finally:
                conn.close()

        characters = "/api/save/characters"
        select = "/api/select-save"
        backups = "/desk-snapshots"
        snapshot = b'{"schemaVersion":34,"state":{}}'
        for host in (local, ip):
            assert request(backups, body=snapshot, host=host) == b"ok"
        for route in (backups, select):
            request(route, 403, b"bad", origin="example.invalid")
            request(route, 403, b"bad", origin=ip)
            request(route, 403, b"bad", host=f"example.invalid:{port}")
        request(characters, 403, host=f"example.invalid:{port}")
        assert len(request(backups)) == 2

        before = request(characters)
        if save is None:
            assert before["profiles"] == []
        else:
            assert before["profiles"] and not before["snapshot"]
            assert "点位库" in request("/scan", 422)["error"]
        request(select, body=payload)
        read = request(characters)
        profiles = read["profiles"]
        assert read["snapshot"] and profiles
        if save:
            assert profiles == before["profiles"]
        assert all(not {"states","steam_id","path","map_error"}.intersection(p) for p in profiles)
        assert any(len(p.get("stats", [])) == 8 and sum(p["stats"]) == p["level"] + 79
                   and p.get("owned") for p in profiles)
        assert "点位库" in request("/scan", 422)["error"]
        request(select, 422, b"x"*512)
        assert read == request(characters, host=ip)
        init_map()
        request(select, body=payload, host=ip)
        assert read == request(characters)
        scan = request("/scan")
        assert scan["snapshot"] and len(scan["markers"]) == expected_points
        assert all(len(p["states"]) == expected_points for p in scan["profiles"])
        assert any(module.MISSING in p["states"] or module.TAKEN in p["states"]
                   for p in scan["profiles"])


def run(base, installed, save=None):
    script = root/"elden_loot.py"
    if installed:
        (base/"resources").mkdir()
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(root/"安装包工程/make.py")],
                       cwd=root, check=True, env=dict(os.environ, RING_STAGE=str(base)))
        script = base/"service.py"
    spec = importlib.util.spec_from_file_location("loot102", script)
    module = importlib.util.module_from_spec(spec)
    with (patch.dict(os.environ, LOCALAPPDATA=str(base/"profile")),
          patch.object(sys, "executable", str(base/"RingDeskService.exe"))):
        spec.loader.exec_module(module)
    atlas = base/"resources/atlas" if installed else module.ROOT/"atlas"
    pointdir = base/"resources/markers" if installed else module.ENGINE/"data"
    def init_map():
        atlas.mkdir(parents=True)
        pointdir.mkdir(parents=True)
        if save:
            shutil.copyfile(assets/"resources/atlas/coords.json", atlas/"coords.json")
            for name in ("items.json", "eventflag_bst.txt"):
                shutil.copyfile(assets/"resources/markers"/name, pointdir/name)
        else:
            (atlas/"coords.json").write_text('{"A":[1,0,0]}', "utf8")
            (pointdir/"items.json").write_text(json.dumps({"markers":[
                dict(map="m10_00",master="M00",px=1,py=1,flag=1001,multi=False)]}), "utf8")
            (pointdir/"eventflag_bst.txt").touch()
        if not installed:
            module.READY.write_text(json.dumps({"commit":module.COMMIT}), "utf8")

    if save:
        payload = save.read_bytes()
        reader = importlib.util.spec_from_file_location("er_save", assets/"er_save.py")
        parser = importlib.util.module_from_spec(reader)
        reader.loader.exec_module(parser)
    else:
        payload = b"BND4" + bytes(636)
        character = dict(index=0, active=True, name="Fixture", level=1)
        parser = SimpleNamespace(
            read_entries=lambda data: [(448 + i*16,16) for i in range(12)],
            verify_checksums=lambda data: data == payload,
            read_profiles=lambda data: {"profiles":[character]},
            slot_payload=lambda data,index: b"",
            read_character=lambda pay: character,
            load_flag_groups=lambda path: {},
            EventFlags=lambda pay,groups: {1001:True})
        module.build_inventory101 = lambda pay,ch: dict(stats=[10]*8,origin=9,owned=["W11010000"])
    with patch.dict(sys.modules, er_save=parser), patch.object(sys, "path", list(sys.path)):
        exercise(module, save, payload, init_map, 3347 if save else 1)
    if save:
        assert hashlib.sha256(save.read_bytes()).digest() == hashlib.sha256(payload).digest()
    print("PASS", "packaged service" if installed else "desktop service",
          "real copy" if save else "fixture", "loopback, map-free import, rollback and map scan")


if __name__ == "__main__":
    saves = [None]
    if os.environ.get("RING_TEST_SAVE"):
        saves.append(Path(os.environ["RING_TEST_SAVE"]).resolve(strict=True))
    for chosen in saves:
        for packaged in (False, True):
            with tempfile.TemporaryDirectory() as tmp:
                run(Path(tmp), packaged, chosen)
