# 开发与纠错

欢迎提交 [Issue](https://github.com/deeplegeseek/Elden-Ring-Compendium/issues/new/choose) 或针对 main 分支的 Pull Request。请用最小复现案例说明改动，注明证据来自规则文件、公式推导、社区资料还是实际测试。结论不明确时请保留待核标记。请勿提交个人存档、备份、令牌、游戏程序或原始规则二进制文件。

## 代码导航

| 要查的问题 | 主要文件 |
| --- | --- |
| 物品、配装、属性曲线 | [图鉴数据](project/src/site/data.json)、[属性计算](project/src/site/logic.js)、[界面与备份](project/src/site/ui.js) |
| 战技、法术、左右手动作、伤害和削韧 | [战斗计算](project/src/site/battle.js)、[战斗数据](project/src/site/battle.json) |
| 敌人阶段与历史标识 | [标识校验](project/src/enemy_registry.py)、[标识表](project/src/enemy-ids.json) |
| 地图、固定点与读档 | [服务](project/src/elden_loot.py)、[地图](runtime/resources/atlas)、[标记](runtime/resources/markers)、[读取器](runtime/er_save.py) |
| 桌面启动和安装 | [启动器](project/src/app.py)、[安装工程](project/src/安装包工程)、[构建入口](project/src/build.py) |

## 快速预览

在仓库根目录运行下列命令，打开 http://127.0.0.1:8765/book/index.html 。预览只服务图鉴和模拟页面。存档、地图与本机快照需要安装版服务。根目录的演示与测试独立于完整项目。

```powershell
python preview.py
```

## 回归测试

Windows x64，Python 3.11 或 3.12，Node.js 和 Edge。建议在虚拟环境中安装依赖。以下命令从仓库根目录开始。

```powershell
node test.js
python -B test_registry.py
Set-Location project/src
python -m pip install -r requirements.txt
python -B -X utf8 build.py --test
```

三个测试入口分别是 tests/run.py、tests/extra36.py 和 tests/build_test.py。项目使用已提取的 JSON 快照。修改当前数据时直接编辑 site 中的文件，并补充测试。history 里的旧版脚本和快照供追溯，一些提取脚本依赖本机游戏、外部资料和历史目录。仓库不提供从任意版本原始游戏重新生成全部历史数据的保证。extract.py 中的地图资料路径由环境变量 RING_MAP_RESEARCH 指定。

## 重建完整安装包

在 [Releases](https://github.com/deeplegeseek/Elden-Ring-Compendium/releases/tag/v1.0.0) 下载 atlas.pack，放入仓库的 runtime 目录，不要解压。安装 Inno Setup 6.4.3。从上一步的 project/src 目录继续，按照本机位置修改 ISCC.exe 的路径。

```powershell
python ../../verify_runtime.py
python -B -X utf8 build.py --assets ../../runtime --iscc "C:/Program Files (x86)/Inno Setup 6/ISCC.exe" --pyinstaller (Get-Command pyinstaller).Source
```

安装包输出到 project 目录，构建暂存位于 work/release101public。需要安装和卸载验收时请用独立测试环境和自己的存档副本，详见 [BUILD.md](project/src/BUILD.md)。打包依赖校验的是 runtime 目录。仓库未附带个人环境、历史抓取的网页缓存、游戏原始二进制文件和本机验收日志。
