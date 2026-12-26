# -*- coding: utf-8 -*-
"""
交界地拾遗志 — Windows / Steam 原版 Elden Ring 固定拾取点检查器

    py -3 elden_loot.py selftest    只测试三态判定，不联网
    py -3 elden_loot.py setup       安装依赖，从本机游戏生成点位和地图
    py -3 elden_loot.py             选择存档并打开本机地图
    py -3 elden_loot.py check "D:\\backup\\ER0000.sl2"

只读取存档，不写存档，不打开游戏进程，不读取游戏内存。
"""

import argparse
import functools
import io
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import tempfile
import threading
import urllib.request
import venv
import webbrowser
import zipfile
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit


SITE=Path(__file__).resolve().parent/"site"
PACKAGED_MARKERS = None
ROOT=Path(os.environ["LOCALAPPDATA"])/"EldenLoot"
WORK = ROOT / "loot_checker_data"
ENGINE = WORK / "engine"
VENV = WORK / "venv"
READY = WORK / "ready.json"

COMMIT = "48f42e570ada1dd28717d7ce56aaeb92ee14521b"
UPSTREAM = "https://github.com/egormagurin/EldenRingMap"
SOURCE_ZIP = (
    "https://codeload.github.com/egormagurin/EldenRingMap/zip/" + COMMIT
)

TAKEN = "已拾取"
MISSING = "未拾取"
UNKNOWN = "未知"

# 只装到项目自己的虚拟环境，不改用户全局 Python。
PACKAGES = [
    "zstandard",
    "pycryptodome",
    "pillow",
    "texture2ddecoder",
    "numpy",
]

ENGINE_FILES = {
    "tools/er_save.py",
    "tools/build_markers.py",
    "tools/enumerate_maps.py",
    "tools/extract_items.py",
    "tools/extract_tiles.py",
    "data/eventflag_bst.txt",
    "web/js/map.js",
}

HTML = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>交界地拾遗志</title>
<style>
* { box-sizing:border-box; }
body {
  margin:0; background:#191b18; color:#eee9dc;
  font:15px/1.5 system-ui,"Microsoft YaHei",sans-serif;
}
header,footer { padding:12px 16px; }
header { display:flex; flex-wrap:wrap; align-items:center; gap:9px; }
h1 { font-size:21px; color:#ecd09a; margin:0 12px 0 0; }
label { display:flex; align-items:center; gap:5px; }
select,input,button {
  background:#2e3029; color:#f1eee5; border:1px solid #686858;
  padding:7px; border-radius:4px; font:inherit;
}
button { cursor:pointer; }
button:disabled { opacity:0.55; cursor:wait; }
#summary { background:#272a24; padding:8px 16px; min-height:38px; }
#workspace { display:flex; min-height:calc(100dvh - 182px); }
#map { flex:1; min-width:0; height:calc(100dvh - 182px); display:block; touch-action:none; }
#side { width:310px; max-width:32vw; background:#252920; display:flex; flex-direction:column; }
#listTitle { padding:10px 12px; color:#ecd09a; border-bottom:1px solid #555a4b; }
#list { overflow:auto; flex:1; max-height:calc(100dvh - 182px); }
.point { display:block; width:100%; text-align:left; border:0; border-bottom:1px solid #3d4439;
  border-radius:0; padding:7px 12px; background:transparent; color:#eee9dc; }
.point:hover,.point.active { background:#46503e; }
.point small { display:block; font-size:11px; }
#note { color:#e3cfaa; overflow-wrap:anywhere; }
small { color:#b7b7aa; }
@media (max-width:800px) {
  #workspace { display:block; }
  #map { width:100%; height:55vh; }
  #side { width:100%; max-width:none; }
  #list { max-height:25vh; }
}
</style>
<link rel="stylesheet" href="/app/frame.css"><link rel="stylesheet" href="/app/layout.css"></head>
<body>
<header>
  <a id="guide" style="color:#ecd09a;text-decoration:none;border:1px solid #766443;padding:7px" href="/">← 全图攻略</a><h1>存档查漏</h1>
  <label>角色 <select id="char"></select></label>
  <label>地图 <select id="layer"></select></label>
  <label>状态
    <select id="filter">
      <option>未拾取</option><option>已拾取</option>
      <option>未知</option><option>全部</option>
    </select>
  </label>
  <label>类别 <select id="category"><option value="">全部</option></select></label>
  <input id="query" aria-label="搜索" placeholder="物品名 / 地图编号">
  <button id="totals32" onclick="loot32()">四层统计</button><button id="reload">重读存档</button>
  <button id="fit">全图</button>
</header>
<dialog id="ledger32" style="color:#eee;background:#1b211e;max-width:90vw;max-height:78vh;overflow:auto"></dialog><div id="summary" role="status">正在加载……</div>
<main id="workspace">
  <canvas id="map" aria-label="固定拾取点地图"></canvas>
  <aside id="side"><div id="listTitle">当前筛选点位</div><div id="list"></div></aside>
</main>
<footer>
  <div id="note">滚轮缩放，拖动平移；点击点位查看物品、高度和地图编号。</div>
  <small>白：未拾取（含尚未到达的地区）　绿：已拾取　金：未知。统计只覆盖已成功建立映射的固定宝物。</small>
</footer>
<script src="/map.js"></script>
<script>
"use strict";
const el = id => document.getElementById(id);
const char = el("char"), layer = el("layer"), filter = el("filter"), category = el("category");
const query = el("query"), summary = el("summary"), note = el("note");
const pointList = el("list"), listTitle = el("listTitle");
const layerNames = {
  A:"交界地·地表", B:"交界地·地下",
  D:"幽影之地", C:"灰城"
};
let manifest = null, doc = null, map = null, visible = [], selected = -1;
const categoryNames = {
  ammo:"弹药", armaments:"武器与盾", armour:"防具", ashes_of_war:"战灰",
  bell_bearings:"铃珠", celestial_dew:"星星泪滴", consumables:"消耗品",
  cookbooks:"制作笔记", crafting_materials:"制作材料", crystal_tears:"结晶露滴",
  deathroot:"死根", gloveworts:"铃兰", golden_runes:"黄金卢恩",
  golden_runes_low:"低阶黄金卢恩", greases:"油脂", great_gloveworts:"大朵铃兰",
  imbued_sword_keys:"魔石剑钥匙", incantations:"祷告", larval_tears:"泪滴幼体",
  lost_ashes:"失力战灰", memory_stones:"记忆石", misc:"其他",
  mp_fingers:"联机道具", pots_n_perfumes:"壶与调香瓶", prattling_pates:"唤声泥颅",
  prayerbooks:"祷告书", progression:"关键道具", reusables:"可重复使用物品",
  rune_arcs:"特殊消耗品", scadutree_fragments:"幽影树碎片",
  seedbed_curses:"温床的诅咒", seeds_tears:"种子与露滴", smithing_stones:"锻造石",
  smithing_stones_low:"低阶锻造石", smithing_stones_rare:"稀有锻造石",
  sorceries:"魔法", spirits:"骨灰", stat_boosts:"增益物品",
  stonesword_keys:"石剑钥匙", talismans:"护符", throwables:"投掷物",
  utilities:"工具", whetblades:"砥石刀"
};

function loot32(){
 const p=doc?.profiles?.[char.selectedIndex]
 if(!p)return
 const dialog=el('ledger32'),en=localStorage.getItem('desk.locale')==='en',t=(z,e)=>en?e:z
 dialog.replaceChildren()
 const close=document.createElement('button');close.textContent=t('关闭','Close');close.onclick=()=>dialog.close();dialog.append(close)
 const title=document.createElement('h2');title.textContent=t('当前角色 · 四层固定拾取','Fixed pickups · current character');dialog.append(title)
 const by=document.createElement('select')
 for(const [key,z,e]of [['master','地图层','Layer'],['cat','物品类别','Category'],['map','地图编号','Map ID']])by.add(new Option(t(z,e),key))
 dialog.append(by)
 const box=document.createElement('div');dialog.append(box)
 function render(){
  const rows=new Map(),reasons=[0,0,0],total=t('全部','All')
  doc.markers.forEach((m,i)=>{
   const s=p.states[i],k=m[by.value]||'—'
   const idx=s==='已拾取'?0:s==='未拾取'?1:2
   if(idx===2)reasons[m.multi?0:m.flag===11007850?1:2]++
   for(const key of [total,by.value==='master'?(en?k:layerNames[k]):k]){
    if(!rows.has(key))rows.set(key,[0,0,0])
    rows.get(key)[idx]++
   }
  })
  const table=document.createElement('table');table.style.cssText='width:100%;text-align:right;border-spacing:12px 6px'
  function insert(cols){const tr=table.insertRow();for(const v of cols)tr.insertCell().textContent=v}
  insert([t('分组','Group'),t('总计','Total'),t('已拾取','Taken'),t('遗漏','Missing'),t('未知','Unknown'),t('可判定完成率','Known %')])
  for(const [k,[a,b,c]] of rows)insert([k,a+b+c,a,b,c,a+b?(100*a/(a+b)).toFixed(1)+'%':'—'])
  const note=document.createElement('p')
  note.textContent=t('未知不计入分母。多点共用 / 共享旗标 / 其他读取限制分别为 ','Unknowns excluded. Multiple placements / shared flag / other unknowns ')+reasons.join(' / ')+t('。事件旗标未逐点实测，任务与随机掉落不在统计内。',' · Flags not playtested. Excludes quests and random drops.')
  box.replaceChildren(note,table)
 }
 by.onchange=render;render();dialog.showModal()
}

function itemName(m) {
  const n = m.names || {};
  return n.zh || n.en || m.id || "未知物品";
}

function showMarker(row) {
  window.revealPoint?.();
  selected = row.i;
  const m = row.m;
  note.textContent = `${itemName(m)} · ${row.state}`
    + `　｜　地图 ${m.map}　高度 ${m.h} m`
    + `　｜　道具批次 ${m.lot}　事件标记 ${m.flag}`
    + (row.state === "未知" ? "　｜　此点不能可靠地独立判断。" : "");
  map.centerOn(m.px - (window.innerWidth>=1000 && !document.body.classList.contains("fold") ? 155 : 0)/Math.max(map.scale,0.85), m.py, Math.max(map.scale, 0.85));
  for (const active of pointList.querySelectorAll(".active")) active.classList.remove("active");
  const button = pointList.querySelector(`[data-index="${row.i}"]`);
  if (button) { button.classList.add("active"); button.scrollIntoView({block:"nearest"}); }
  map.requestDraw();
}

function renderList() {
  listTitle.textContent = `当前筛选点位：${visible.length}`;
  const fragment = document.createDocumentFragment();
  visible.forEach(row => {
    const button = document.createElement("button");
    button.className = "point";
    button.dataset.index = String(row.i);
    button.textContent = itemName(row.m);
    const meta = document.createElement("small");
    meta.textContent = `${categoryNames[row.m.cat] || row.m.cat || "其他"} · ${row.m.map} · 高度 ${row.m.h} m`;
    button.append(meta);
    button.onclick = () => showMarker(row);
    fragment.append(button);
  });
  pointList.replaceChildren(fragment);
}

function update() {
  visible = [];
  selected = -1;
  note.textContent = "滚轮缩放，拖动平移；点击点位查看详情。";
  if (!doc || char.selectedIndex < 0) {
    pointList.replaceChildren();
    listTitle.textContent = "当前筛选点位";
    if (map) map.requestDraw();
    return;
  }

  const p = doc.profiles[char.selectedIndex];
  const q = query.value.trim().toLowerCase();
  const counts = {"已拾取":0,"未拾取":0,"未知":0};

  doc.markers.forEach((m, i) => {
    if (m.master !== layer.value) return;
    const state = p.states[i];
    counts[state]++;
    const text = [
      itemName(m), (m.names || {}).en || "", m.map || "", String(m.lot)
    ].join(" ").toLowerCase();
    if ((filter.value === "全部" || state === filter.value)
        && (!category.value || m.cat === category.value)
        && (!q || text.includes(q))) {
      visible.push({m, i, state});
    }
  });

  summary.textContent = p.error
    ? p.error + "；该角色没有任何点被判为未拾取。"
    : `当前地图：未拾取 ${counts["未拾取"]}　已拾取 ${counts["已拾取"]}`
      + `　未知 ${counts["未知"]}　｜　当前筛选显示 ${visible.length} 个点`;
  renderList();
  if (map) map.requestDraw();
}

function changeLayer() {
  const key = layer.value, info = manifest.masters[key];
  if (!info) return; window.syncLayer?.(key); el("guide").href="/?layer="+key;
  let canvas = el("map");
  if (map) {
    map.destroy();
    const next = canvas.cloneNode(false);
    canvas.replaceWith(next);
    canvas = next;
  }
  visible = [];
  const index = info.tiles
    ? Object.fromEntries(Object.entries(info.tiles).map(
        ([zoom, pairs]) => [zoom, new Set(pairs.map(pair => pair.join(",")))]
      ))
    : null;

  map = new TileMap(canvas, {
    width:info.width, height:info.height,
    nativeZoom:info.nativeZoom, tileSize:manifest.tileSize || 256,
    tileIndex:index,
    tileUrl:(z,x,y) => `/tiles/${key}/${z}/${x}/${y}.${manifest.format || "webp"}`,
    drawOverlay:(ctx, viewport) => {
      if (window.markersOff) return;
      for (const row of visible) {
        const [x,y] = viewport.toScreen(row.m.px, row.m.py);
        ctx.beginPath();
        ctx.arc(x, y, row.i === selected ? 7 : 3.6, 0, Math.PI * 2);
        ctx.fillStyle = row.state === "未拾取" ? "#fff"
          : row.state === "已拾取" ? "#86ce91" : "#efb45f";
        ctx.fill();
        ctx.strokeStyle = row.i === selected ? "#f5bc42" : "#37382f";
        ctx.lineWidth = row.i === selected ? 2 : 1;
        ctx.stroke();
      }
    },
    onClick:(x,y) => {
      if (window.markersOff) return;
      let best = null, distance = 100;
      for (const row of visible) {
        const [sx,sy] = map.toScreen(row.m.px, row.m.py);
        const d = (x-sx)**2 + (y-sy)**2;
        if (d < distance) { distance = d; best = row; }
      }
      if (!best) return;
      showMarker(best);
    }
  });
  map.maxScale=1.35; map.fit();
  update();
}

async function reload() {
  const btn = el("reload");
  btn.disabled = true;
  const oldSlot = char.value;
  try {
    const res = await fetch("/scan", {cache:"no-store"});
    const data = await res.json();
    if (!res.ok) throw Error(data.error || `HTTP ${res.status}`);
    doc = data;
    if(!data.profiles.length){
      doc=null;visible=[];selected=-1;char.replaceChildren();renderList();map?.requestDraw()
      summary.textContent=localStorage.getItem('desk.locale')==='en'?'Choose a save or copy above.':'请在上方选择存档或副本'
      return
    }
    if(data.snapshot)btn.textContent=localStorage.getItem('desk.locale')==='en'?'Reload copy':'重读所选副本'
    const oldCategory = category.value;
    const cats = [...new Set(data.markers.map(m => m.cat).filter(Boolean))].sort();
    category.replaceChildren(new Option("全部", ""), ...cats.map(c => new Option(categoryNames[c] || c, c)));
    if (cats.includes(oldCategory)) category.value = oldCategory;
    char.replaceChildren(...data.profiles.map(
      p => new Option(`槽 ${p.slot} · ${p.name} Lv.${p.level}`, String(p.slot))
    ));
    if ([...char.options].some(o => o.value === oldSlot)) char.value = oldSlot;
    update();
  } catch (err) {
    doc = null; visible = []; selected = -1; renderList();
    char.replaceChildren();
    if (map) map.requestDraw();
    summary.textContent = "读取失败：" + err.message;
    note.textContent = "已清除旧结果。请等游戏保存完毕再重试。";
  } finally { btn.disabled = false; }
}

(async () => {
  try {
    const res = await fetch("/manifest", {cache:"no-store"});
    if (!res.ok) throw Error("找不到地图清单，请重新执行 setup。");
    manifest = await res.json();
    for (const key of Object.keys(manifest.masters || {})) {
      layer.add(new Option(layerNames[key] || key,key));
    }
    if (!layer.options.length) throw Error("地图清单为空。");
    const start=new URLSearchParams(location.search).get("layer"); layer.value=Object.hasOwn(manifest.masters,start)?start:"A";
    layer.onchange = changeLayer;
    char.onchange = filter.onchange = category.onchange = query.oninput = update;
    el("reload").onclick = reload;
    el("fit").onclick = () => map && map.fit();
    changeLayer();
    await reload();
  } catch (err) { summary.textContent = "初始化失败：" + err.message; }
})();
</script>
<script src="/app/layout.js"></script></body>
</html>"""


def choose_path(*, directory=False):
    """文件对话框只返回用户明确选择的路径。"""
    import tkinter as tk
    from tkinter import filedialog

    window = tk.Tk()
    window.withdraw()
    try:
        if directory:
            value = filedialog.askdirectory(
                title="选择含 eldenring.exe 和 regulation.bin 的 Game 文件夹"
            )
        else:
            start = Path(os.environ.get("APPDATA", ".")) / "EldenRing"
            value = filedialog.askopenfilename(
                title="选择 ER0000.sl2 或其备份副本",
                initialdir=str(start if start.is_dir() else Path.home()),
                filetypes=[
                    ("Elden Ring 存档或备份", "*.sl2 *.bak"),
                    ("所有文件", "*.*"),
                ],
            )
        return Path(value).resolve() if value else None
    finally:
        window.destroy()


def source_file_allowed(rel):
    if rel in ENGINE_FILES:
        return True
    if rel.startswith("tools/erlib/") and rel.endswith(".py"):
        return "memory" not in rel.lower()
    if rel.startswith("data/paramdefs/") and rel.endswith(".xml"):
        return True
    if rel.startswith("data/mfg/") and rel.endswith(".json"):
        return True
    return False


def download_engine(target=ENGINE):
    print("获取固定版本的解析器及地图提取源码……", flush=True)
    request = urllib.request.Request(
        SOURCE_ZIP, headers={"User-Agent": "Elden-Loot-Checker/1"}
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        archive = response.read(64 * 1024 * 1024 + 1)
    if len(archive) > 64 * 1024 * 1024:
        raise RuntimeError("源码归档超出大小限制。")

    present = set()
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        for info in z.infolist():
            parts = PurePosixPath(info.filename).parts
            if info.is_dir() or len(parts) < 2:
                continue
            if parts[0] != "EldenRingMap-" + COMMIT:
                continue
            rel = "/".join(parts[1:])
            if ".." in parts or "\\" in rel or ":" in rel:
                continue
            if not source_file_allowed(rel):
                continue
            dest = target.joinpath(*parts[1:])
            dest.parent.mkdir(parents=True, exist_ok=True)
            with z.open(info) as src, dest.open("wb") as dst:
                shutil.copyfileobj(src, dst)
            present.add(rel)

    missing = ENGINE_FILES - present
    if missing:
        raise RuntimeError("上游源码缺失：" + ", ".join(sorted(missing)))


def patch_item_extractor(target=ENGINE):
    """
    上游按 lot 选一个代表放置点，适合在全图上显示。
    本工具额外记录该 lot 被扫描到几次；不能唯一对应时输出未知。
    """
    path = target / "tools/extract_items.py"
    text = path.read_text(encoding="utf-8")
    changes = [
        (
            "from build_markers import LegacyConv, place, LOCALES",
            'from build_markers import LegacyConv, place\n'
            'LOCALES = {"en": "engus", "zh": "zhocn"}',
        ),
        (
            "    placements = {}",
            "    occurrences = Counter()\n    placements = {}",
        ),
        (
            "            prev = placements.get(lot_id)",
            "            occurrences[lot_id] += 1\n"
            "            prev = placements.get(lot_id)",
        ),
        (
            '"lot": lot_id,',
            '"lot": lot_id, "multi": occurrences[lot_id] != 1,',
        ),
    ]
    for old, new in changes:
        if text.count(old) != 1:
            raise RuntimeError("提取器版本不匹配，停止生成，以免误判。")
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")


def setup(game_dir=None):
    if os.name != "nt" or sys.maxsize < 2**32:
        raise RuntimeError("生成游戏地图需要 Windows 和 64 位 Python。")
    if sys.version_info[:2] not in ((3, 11), (3, 12)):
        raise RuntimeError("请使用 64 位 Python 3.11 或 3.12。")

    game = Path(game_dir).resolve() if game_dir else choose_path(directory=True)
    if game is None:
        print("已取消。")
        return
    if not all((game / name).is_file() for name in ("eldenring.exe", "regulation.bin")):
        raise RuntimeError("所选文件夹须同时包含 eldenring.exe 和 regulation.bin。")

    WORK.mkdir(parents=True, exist_ok=True)
    # 在临时目录完成提取；下载或生成失败时，旧地图和 ready.json 仍可离线使用。
    with tempfile.TemporaryDirectory(prefix="engine_build_", dir=WORK) as tmp:
        build_engine = Path(tmp) / "engine"
        download_engine(build_engine)
        patch_item_extractor(build_engine)

        py = VENV / "Scripts/python.exe"
        if not py.is_file():
            print("创建项目虚拟环境……", flush=True)
            venv.EnvBuilder(with_pip=True).create(VENV)

        subprocess.run(
            [str(py), "-m", "pip", "install", *PACKAGES], check=True
        )
        env = dict(os.environ)
        env["ER_GAME_DIR"] = str(game)
        env.pop("ER_MOD_DIR", None)
        env["PYTHONUTF8"] = "1"
        env["PYTHONUNBUFFERED"] = "1"

        steps = [
            ("扫描地图文件", "enumerate_maps.py"),
            ("关联固定拾取点、事件标记和中英文物品名", "extract_items.py"),
            ("从本机游戏生成地图图块", "extract_tiles.py"),
        ]
        for number, (label, script) in enumerate(steps, 1):
            print(f"\n[{number}/{len(steps)}] {label}……", flush=True)
            subprocess.run(
                [str(py), str(build_engine / "tools" / script)],
                cwd=build_engine, env=env, check=True,
            )

        markers = load_json(build_engine / "data/items.json").get("markers", [])
        masters = load_json(build_engine / "web/tiles/manifest.json").get("masters", {})
        if not markers or not any(m.get("tiles") for m in masters.values()):
            raise RuntimeError("未生成有效点位或地图图块。请查看前面的提取日志。")

        previous = WORK / f"engine_previous_{os.getpid()}"
        if previous.exists():
            raise RuntimeError("旧地图备份目录已存在；停止替换以免覆盖。")
        had_engine = ENGINE.exists()
        if had_engine:
            ENGINE.rename(previous)
        try:
            build_engine.rename(ENGINE)
            ready_temp = WORK / f".ready_{os.getpid()}.json"
            ready_temp.write_text(
                json.dumps({"commit": COMMIT, "markers": len(markers)}),
                encoding="utf-8",
            )
            ready_temp.replace(READY)
        except BaseException:
            if ENGINE.exists():
                remove_engine_tree(ENGINE)
            if had_engine:
                previous.rename(ENGINE)
            raise
        if had_engine:
            remove_engine_tree(previous)
    print(f"\n完成：本机提取到 {len(markers)} 条固定宝物记录。")
    print("现在可以点击应用中的‘检查存档并打开地图’。")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def remove_engine_tree(path):
    """Only remove a generated engine directory beneath this tool's data folder."""
    root = WORK.resolve()
    target = path.resolve()
    if not target.is_relative_to(root) or target == root:
        raise RuntimeError("拒绝清理数据目录外的路径。")
    shutil.rmtree(target)


def classify(marker, flag_counts, read_flag):
    """只有可独立判断的记录才返回已拾取或未拾取。"""
    flag = marker.get("flag")
    if type(flag) is not int or flag <= 0:
        return UNKNOWN
    # 缺少 multi 字段也不猜测：可能是旧点位库。
    if marker.get("multi") is not False or flag_counts.get(flag, 0) != 1:
        return UNKNOWN

    value = read_flag(flag)
    if value is None:
        return UNKNOWN
    if value == 1:
        return TAKEN
    if value == 0:
        return MISSING
    return UNKNOWN


def selftest():
    counts = Counter({1001: 1, 1002: 1, 1003: 2, 1004: 1})
    bits = {1001: 1, 1002: 0, 1003: 0}
    tests = [
        ({"flag":1001, "multi":False}, TAKEN),
        ({"flag":1002, "multi":False}, MISSING),
        ({"flag":1003, "multi":False}, UNKNOWN),  # 共用标记
        ({"flag":1001, "multi":True}, UNKNOWN),   # 多个放置
        ({"flag":1004, "multi":False}, UNKNOWN),  # 存档没有该组
        ({"flag":1002}, UNKNOWN),                 # 旧点位库
        ({"flag":0, "multi":False}, UNKNOWN),
    ]
    for marker, expected in tests:
        actual = classify(marker, counts, bits.get)
        if actual != expected:
            raise AssertionError(f"{marker}: {actual!r} != {expected!r}")
    print(f"{len(tests)} 项三态判定测试通过。此测试不验证游戏版本兼容性。")


def build_inventory101(pay, ch):
    """Held inventory only. Layout follows er_save and ClayAmore/ER-Save-Lib
    (src/save/user_data_x.rs, src/api/inventory.rs). Never infer from loot flags.
    """
    import struct
    g = ch["_player_game_data_offset"]
    stats = [ch[key] for key in ("vigor", "mind", "endurance", "strength",
                                 "dexterity", "intelligence", "faith", "arcane")]
    if any(not 1 <= n <= 99 for n in stats) or sum(stats) != ch["level"] + 79:
        return {}
    origin = pay[g + 0xB7]
    if origin > 9:
        return {}
    result = dict(stats=stats, origin=origin)
    ids = {}
    cursor = 0x20
    while cursor < g:
        handle, item = struct.unpack_from("<II", pay, cursor)
        cursor += 8 + {8:13, 9:8}.get(handle >> 28, 0)
        if handle and item != 0xFFFFFFFF:
            ids[handle] = item & 0x0FFFFFFF
    if cursor != g:
        return result
    cursor = g + 0x1B0 + 13*16 + 3*0x58 + 0x1C
    owned = set()
    for capacity in (2688, 384):
        count, = struct.unpack_from("<I", pay, cursor)
        if count > capacity:
            return result
        cursor += 4
        used = 0
        for _ in range(capacity):
            handle, quantity, _ = struct.unpack_from("<III", pay, cursor)
            cursor += 12
            if not quantity or not handle:
                continue
            used += 1
            kind = handle >> 28
            n = ids.get(handle) if kind in (8,9,12) else handle & 0x0FFFFFFF
            if n is None or kind not in (8,9,10,11,12):
                continue
            if kind == 8:
                n -= n % 10000  # group upgrades and affinities by weapon
            owned.add({8:"W",9:"P",10:"A",11:"G",12:"J"}[kind] + str(n))
        if used != count:
            return result
    result["owned"] = sorted(owned)
    return result


def scan_save(er, path, markers=(), counts=None, groups=None):
    # 先做大小和容器边界检查，再让解析器走角色槽的变长结构。
    if isinstance(path, bytes):
        data = path
    elif path.stat().st_size > 64 * 1024 * 1024:
        raise ValueError("文件过大，不是支持的原版 PC 存档。")
    else:
        data = path.read_bytes()
    if len(data) < 448 or data[:4] != b"BND4":
        raise ValueError("文件不是支持的 PC BND4 存档。")

    entries = er.read_entries(data)
    if len(entries) != 12 or any(
        off < 448 or size < 16 or off + size > len(data)
        for off, size in entries
    ) or any(off + size > following[0] for (off, size), following in zip(entries, entries[1:])):
        raise ValueError("存档条目越界或格式不匹配。")
    if not er.verify_checksums(data):
        raise ValueError("存档校验失败。请等游戏保存完毕，或改选正常退出后的副本。")

    profiles = []
    for pr in er.read_profiles(data)["profiles"]:
        if not pr["active"]:
            continue
        build_data = {}
        states = [UNKNOWN] * len(markers)
        map_error = ""
        try:
            pay = er.slot_payload(data, pr["index"])
            ch = er.read_character(pay)
            if ch["name"] != pr["name"] or ch["level"] != pr["level"]:
                raise ValueError("角色槽与角色摘要不一致")
            error = ""
            try:
                build_data = build_inventory101(pay, ch)
            except (IndexError, ValueError, KeyError, ArithmeticError):
                pass  # Unsupported inventory never affects verified pickup flags.
            if markers:
                try:
                    flags = er.EventFlags(pay, groups)
                    states = [classify(m, counts, flags.get) for m in markers]
                except Exception:
                    map_error = "该角色的拾取标记无法读取，所有点位按未知处理。"
        except (AssertionError, ValueError, IndexError, KeyError,
                OverflowError, ArithmeticError) as exc:
            error = f"该角色解析失败：{exc or type(exc).__name__}"
        except Exception as exc:
            # 不支持的结构同样不能当成全图未拾取。
            states = [UNKNOWN] * len(markers)
            error = f"不支持该角色的数据结构：{type(exc).__name__}: {exc}"
        profiles.append({
            "slot": pr["index"] + 1,
            "name": pr["name"],
            "level": pr["level"],
            **build_data,
            "states": states,
            "error": error,
            **({"map_error": map_error} if map_error else {}),
        })
    if not profiles:
        raise ValueError("没有找到使用中的角色槽。")
    return profiles


def point_inputs(er, atlas):
    pointdir = PACKAGED_MARKERS
    try:
        if (load_json(READY).get("commit") == COMMIT and
                (ENGINE/"data/items.json").is_file() and
                (ENGINE/"data/eventflag_bst.txt").is_file()):
            pointdir = ENGINE/"data"
    except (OSError, ValueError, AttributeError):
        pass
    if pointdir is None:
        raise ValueError("请先初始化存档点位库")
    markers = load_json(pointdir/"items.json")["markers"]
    if not markers:
        raise ValueError("存档点位库为空")
    tr = load_json(atlas/'coords.json')
    for m in markers:
        k="C" if m["map"].startswith("m11_05") else {"M00":"A","M01":"B","M10":"D","M11":"D"}[m["master"]]
        scale,u,v=tr["B2" if k=="B" and m["px"]+m["py"]>=9120 else k]
        m.update(master=k,px=m["px"]*scale*2+8*u,py=m["py"]*scale*2+8*v)
    return markers, Counter(m["flag"] for m in markers), er.load_flag_groups(pointdir/"eventflag_bst.txt")


def serve(save_path=None, guide=False):
    import mimetypes
    atlas=(ROOT/'atlas').resolve()
    # The desktop launcher passes str(Path("")) == "." for an empty field.
    path=Path(save_path) if save_path and str(save_path) != "." else None
    manifest=json.dumps(dict(format="png",tileSize=256,masters={k:dict(width=16384,height=16384,nativeZoom=6) for k in "ABCD"})).encode()
    uploaded = None
    select_lock = threading.Lock()
    def scan(source, characters_only=False):
        if sys.flags.optimize:
            raise ValueError("存档校验需要启用 Python 断言")
        if PACKAGED_MARKERS is None and str(ENGINE/"tools") not in sys.path:
            sys.path.insert(0, str(ENGINE/"tools"))
        import er_save as er
        inputs = ()
        if not characters_only:
            try:
                inputs = point_inputs(er, atlas)
            except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError, AssertionError):
                pass  # Character data remains available without a working point database.
        return dict(markers=inputs[0] if inputs else [], profiles=scan_save(er,source,*inputs))
    page = HTML.encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def allowed_host(self):
            port = self.server.server_port
            return self.headers.get("Host") in {f"127.0.0.1:{port}", f"localhost:{port}"}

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
            nonlocal uploaded
            import datetime, tempfile
            if (not self.allowed_host() or self.headers.get('Origin') != 'http://' + self.headers['Host']
                    or self.headers.get('Transfer-Encoding') is not None):
                return self.send_error(403)
            if self.path=='/api/select-save':
                if self.headers.get('Content-Type')!='application/octet-stream':
                    return self.send_error(403)
                if not select_lock.acquire(blocking=False):
                    return self.send_error(409)
                try:
                    size = int(self.headers.get('Content-Length','0'))
                    if not 448 <= size <= 64 * 1024 * 1024:
                        return self.send_error(413)
                    self.connection.settimeout(30)
                    content = self.rfile.read(size)
                    if len(content) != size:
                        return self.send_error(400)
                    candidate = scan(content)
                    if not any(not p['error'] for p in candidate['profiles']):
                        raise ValueError('No valid slot')
                    uploaded = candidate  # Keep the parsed result only, never archive the file.
                except Exception:
                    return self.send_bytes(422,b'{"error":"Invalid or unsupported save"}','application/json')
                finally:
                    select_lock.release()
                return self.send_bytes(200,b'{}','application/json')
            if self.path!='/desk-snapshots' or self.headers.get('Content-Type')!='application/json':
                return self.send_error(403)
            try:
                size=int(self.headers.get('Content-Length','0'))
                if not 1<=size<=4194304:return self.send_error(413)
                body=self.rfile.read(size)
                obj=json.loads(body)
                if obj.get('schemaVersion') not in (32,33,34) or not isinstance(obj.get('state'),dict):return self.send_error(400)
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


        def send_bytes(self, status, data, mime, cache="no-store"):
            self.send_response(status)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", cache)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            try:
                self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):
                pass

        def do_GET(self):
            # 只接受从本机这个端口访问，服务不对局域网开放。
            if not self.allowed_host():
                self.send_error(403)
                return
            route = unquote(urlsplit(self.path).path)

            if route=="/desk-snapshots":
                return self.snapshots()
            if route in ("/book","/book/","/book/index.html","/book/ui.js","/book/logic.js","/book/ui.css","/book/data.json","/book/link.js","/book/battle.json","/book/battle.js","/book/planner101.js","/book/changes101.css","/book/saves101.js"):
                name=route.split("/")[-1] if route not in ("/book","/book/") else "index.html"
                self.send_bytes(200,(SITE/name).read_bytes(),{".html":"text/html; charset=utf-8",".js":"text/javascript",".json":"application/json",".css":"text/css"}[Path(name).suffix])
            elif route == "/loot":
                self.send_bytes(200, page.replace(b"</body>",b'<script src="/book/link.js"></script></body>'), "text/html; charset=utf-8")
            elif route == "/map.js":
                try:
                    self.send_bytes(200, (atlas/"viewer.js").read_bytes(), "text/javascript; charset=utf-8")
                except OSError:
                    self.send_error(404)
            elif route == "/manifest":
                self.send_bytes(200, manifest, "application/json")
            elif route in ("/scan", "/api/save/characters"):
                current = uploaded
                characters = route == "/api/save/characters"
                try:
                    status = 200
                    result = current
                    if current is None and path is not None:
                        result = scan(path, characters)
                    if result is None:
                        result = {"profiles":[], "markers":[], "snapshot":False}
                    elif characters:
                        result = {"profiles":[{k:v for k,v in p.items() if k not in ('states','map_error')} for p in result['profiles']],
                                  "snapshot":current is not None}
                    elif not result['markers']:
                        status = 422
                        result = {"error":"角色已读取。查漏需要先初始化点位库，再重新选择存档副本。"}
                    else:
                        profiles = [dict(p, error=p.get('map_error') or p['error']) for p in result['profiles']]
                        result = dict(result, profiles=profiles, snapshot=current is not None)
                except Exception:
                    result = {"error": "存档不可用，请选有效的原版 PC 存档副本。"}
                    status = 422
                self.send_bytes(
                    status,
                    json.dumps(result, ensure_ascii=False).encode("utf-8"),
                    "application/json; charset=utf-8",
                )
            elif route == "/__health":
                self.send_bytes(200,b'ok','text/plain')
            else:
                try:
                    f=(atlas/("index.html" if route=="/" else route.lstrip("/"))).resolve()
                    if not f.is_relative_to(atlas) or not f.is_file() or f.suffix.lower() not in {".html",".png",".jpg",".jpeg",".svg",".js",".css",".webp",".woff",".woff2",".gif",".avif",".json",".ttf"}:
                        return self.send_error(404)
                    mime={".js":"text/javascript",".css":"text/css",".html":"text/html; charset=utf-8"}.get(f.suffix) or mimetypes.guess_type(str(f))[0] or "application/octet-stream"
                    data=f.read_bytes()
                    if f.name=="index.html": data=data.replace(b"</body>",b'<script src="/book/link.js"></script></body>')
                    self.send_bytes(200,data,mime,"private, max-age=86400" if route.startswith("/tiles/") else "no-store")
                except (OSError,ValueError):self.send_error(404)

        def log_message(self, *_args):
            pass

    ThreadingHTTPServer.allow_reuse_address=False
    ThreadingHTTPServer.request_queue_size=128
    portfile=ROOT/"RingDesk"/"port3.txt"
    try:
        last=int(portfile.read_text("ascii"))
    except (OSError,ValueError):
        last=18737
    candidates=[last] if 1024<=last<=65535 else []
    for port in dict.fromkeys(candidates+[18737,18738,18739,18740,0]):
        try:
            server=ThreadingHTTPServer(("127.0.0.1",port),Handler)
            break
        except OSError:
            if port==0:raise
    try:
        portfile.parent.mkdir(exist_ok=True,parents=True)
        portfile.write_text(str(server.server_port),"ascii")
    except OSError:
        pass
    with server:
        url = f"http://127.0.0.1:{server.server_port}/"
        print("已选择：", path)
        print("地图地址：", url)
        if server.server_port != 18737: print("使用备用端口，已尝试记住端口。需要时可从我的数据恢复快照。")
        print("保持应用运行，可在页面顶部切换模式。")
        threading.Timer(0.4, functools.partial(webbrowser.open, url+("book/" if guide else "loot"))).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command", nargs="?", default="check",
        choices=["setup", "check", "guide", "selftest"],
    )
    parser.add_argument("save", nargs="?", help="可选：存档或副本的完整路径")
    args = parser.parse_args()
    if args.command == "setup":
        setup(args.save)
    elif args.command == "selftest":
        selftest()
    else:
        serve(args.save,args.command=="guide")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, ValueError, subprocess.CalledProcessError,
            zipfile.BadZipFile) as exc:
        print("\n错误：", exc, file=sys.stderr)
        sys.exit(1)
