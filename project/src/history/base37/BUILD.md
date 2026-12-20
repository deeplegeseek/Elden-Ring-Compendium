# 法环研习录 3.3 构建

以 site 为唯一运行站点源，包含已核对的 1.17.3 两个 JSON 快照。直接改动站点文件后运行构建。history/legacy35 仅为旧版本留档。data32–34 等历史脚本仅供追溯，不能作为新版发布入口。

Windows 64 位 Python 3.11 或 3.12，Node.js，Edge。测试依赖可通过 python -m pip install -r tests/requirements.txt 安装。也可通过 RING_BROWSER 指定已安装的 Playwright 浏览器通道。

```powershell
python -X utf8 build.py --test
```

这会校验 JS、元数据和站点复制哈希，运行 tests/run.py，并在 dist35 写入 manifest.json。站点采用同卷临时目录暂存，旧版保存在 site-previous-*，替换失败回退。若需手动回退，在关闭程序后将上一个目录恢复为 resources/site。安装包使用 PyInstaller 6.22.3 与 Inno Setup 6.4.3，构建示例为

```powershell
python -X utf8 build.py --stage D:/RingStage --assets D:/RingInputs --pyinstaller pyinstaller --iscc D:/Inno/ISCC.exe --test
```

输入目录需有 atlas.pack、er_save.py、resources/atlas、resources/markers、resources/refresh.py。此次本机对应目录为 ../../work/release26，产出暂存为 ../../work/release33。不得将真实存档放在资源内。生成的安装器在源码上一级。安装测试需 Windows、隔离用户环境，未注册现有安装版，并设置 RING_STAGE 和 RING_TEST_SAVE（测试存档副本绝对路径）。运行 python tests/installed.py，完成后运行 python tests/installed.py remove 仅卸载隔离副本。桌面版通过 pyinstaller desk.spec 独立编译。

打包从已提取的参数快照和地图开始，未实现从全新游戏目录重提取历版审计数据或跨机器可执行文件逐字节一致。发布前应独立确认第三方数据及地图授权。
