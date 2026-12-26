# 法环研习录 1.01 构建

以 site 为唯一运行站点源，包含已核对的 1.17.3 两个 JSON 快照。直接改动站点文件后运行构建。history/legacy35 仅为旧版本留档。data32–34 等历史脚本仅供追溯，不能作为新版发布入口。

Windows 64 位 Python 3.11 或 3.12，Node.js，Edge。测试依赖可通过 python -m pip install -r requirements.txt 安装。也可通过 RING_BROWSER 指定已安装的 Playwright 浏览器通道。

```powershell
python -X utf8 build.py --test
```

测试门禁依次执行 tests/run.py、tests/extra36.py、tests/build_test.py。所有发布入口均执行，包括仅站点与仅资产构建。清单记录通过的脚本、命令、工具和输入哈希。发布目录随安装包和清单一起切换，外部安装包用同卷文件替换，普通失败会回滚目录。断电或文件锁妨碍回滚仍应重新校验。测试日志请放在构建目录之外。
快照 schema 34，兼容 schema 32 的 3.0 至 3.2 和 schema 33 的 3.3、3.4。enemy-ids.json 是历史标识与永久 UUID 的对应表。重排、改名或更新数据时保留既有 key35、legacy36、key36，新记录分配新 UUID，不能重新编号。

运行 python -X utf8 build.py --verify --stage D:/RingStage --assets D:/RingInputs 可校验源文件、资产和产物。工具信息为构建记录，不要求校验机器安装相同工具。
安装包使用 PyInstaller 6.22.3 与 Inno Setup 6.4.3，构建示例为

```powershell
python -X utf8 build.py --stage D:/RingStage --assets D:/RingInputs --pyinstaller pyinstaller --iscc D:/Inno/ISCC.exe --test
```

输入目录需有 atlas.pack、er_save.py、resources/atlas、resources/markers、resources/refresh.py。此次本机对应目录为 ../../work/release26，产出暂存为 ../../work/release101public。不得将真实存档放在资源内。生成的安装器在源码上一级。安装测试需 Windows、隔离用户环境，未注册现有安装版，并设置 RING_STAGE 和 RING_TEST_SAVE（测试存档副本绝对路径）。运行 python tests/installed.py，完成后运行 python tests/installed.py remove 仅卸载隔离副本。桌面版通过 pyinstaller desk.spec 独立编译。

打包从已提取的参数快照和地图开始，未实现从全新游戏目录重提取历版审计数据或跨机器可执行文件逐字节一致。发布前应独立确认第三方数据及地图授权。

默认发布目录为 ../../work/release101public。所有发布均先通过四套测试，结果、日志、工具版本和调用参数列入清单。校验同时检查清单摘要及目录清单。摘要可发现意外改动，不能替代数字签名。
安装测试使用同级独立目录 release101public-smoke，卸载后保留日志。安装测试须在构建后单独运行，结果与对应安装器哈希保存在外部验收记录中。校验时无需重装。
新敌人分配方式见 python enemy_registry.py --help。既有 UUID、历史键及旧下标须保留。

3.11 额外数据脚本为 history/data43.py 与 history/upgrade43.py，依赖原 3.10 快照和本机游戏。先执行 tests/installed.py 全新安装验证，随后 python -X utf8 build.py --attach-acceptance 将安装核验结果写入 manifest，最后 tests/installed.py remove。--test 不指定打包输入时只运行三套测试。

3.12 使用 history/base44 为输入，先运行 history/data44.py 读取本机规则，再运行 history/upgrade44.py 更新界面、版本和回归测试。

3.13 使用 history/base45 为输入。用游戏提取环境运行 history/data45.py 后，运行 history/upgrade45.py。打包后用 tests/installed.py 验收，保留独立安装与卸载记录。

3.14 使用 history/base46 快照和 data46、upgrade46 脚本。

## 1.0 验收流程

history/base100 保存 3.19 快照，仅供追溯。当前站点更新以 1.0.1 快照为基础。核对本机规则时执行 history/rates102.py 和 history/tags102.py，再执行 history/update102.py 合并。使用这三项脚本需要本机 erlib 和相同版本的游戏规则。通常直接构建现有 site 即可。

tests/save102.py 独立检查角色导入和同源请求。在环境变量 RING_TEST_SAVE 指定测试存档副本，RING_TEST_ASSETS 指向本机运行资源目录时，同时检查真实读取流程。

先运行四套构建回归并打包。如已指定 --assets 和 --iscc，打包自动运行回归。独立构建 desk.spec，将桌面程序放在 work/desk101public/dist 或以 RING_DESKTOP 指明路径。将 RING_STAGE 设为本次 release101public 绝对路径，RING_TEST_SAVE 设为用于查漏的存档副本。使用未安装同产品的测试环境。

1. 运行 python -B -X utf8 tests/accept47.py。它启动桌面程序 --verify，比对源码、实际运行目录与发布目录，再测试临时安装和卸载。
2. 运行 python -B -X utf8 build.py --stage <发布目录> --assets <资产目录> --attach-acceptance。
3. 以相同路径运行 --verify。保留同级 release101public-smoke 目录中的 desktop.log、installed.log、install.log、uninstall.log、remove.log、acceptance.json 与 acceptance47.json。重新验收按以上顺序重复。刷新时仍校验源码、资源、安装器和新日志记录。

桌面程序摘要在验收时写入 acceptance47.json 和发布清单。验收和校验使用同一份 desk101public/dist/法环研习录.exe，可设置 RING_DESKTOP 指定桌面程序。运行 build.py --attach-acceptance 通过验收后，自动校验并同步源码上一级及当前用户 Desktop/AI 项目 下的法环研习录.exe。可用 RING_PINNED 指定已存在文件夹内的固定启动器路径。单独跑测试或构建安装器不会覆盖这两份程序。
