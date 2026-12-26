# 法环研习录 1.01 · Elden Ring Compendium

《艾尔登法环》本体和《黄金树幽影》的非官方 Windows 玩家工具。可以查询物品、模拟左右手配装、选择敌人并组合动作，或在地图里查看当前角色漏捡的固定拾取点。

[下载 Windows x64 完整安装包](https://github.com/deeplegeseek/Elden-Ring-Compendium/releases/tag/v1.01) · [提交纠错](https://github.com/deeplegeseek/Elden-Ring-Compendium/issues/new/choose) · [浏览完整源码](project/src) · [开发与复核](CONTRIBUTING.md)

## 1.01 更新

可导入存档加点，按随身装备搭配防具，比较最佳质变，并导出配装分享码或图片。[查看更新与已知限制](CHANGELOG.md)

## 怎么用

- **玩家**　[直接下载完整安装包](https://github.com/deeplegeseek/Elden-Ring-Compendium/releases/download/v1.01/Elden-Ring-Compendium-1.01-Windows-x64-Setup.exe)。安装版包含高清地图和运行环境，无需另下地图包。未做发行者数字签名，下载后请核对发布页的 SHA-256。
- **开发者**　克隆本仓库的 main 分支或[下载完整源码](https://github.com/deeplegeseek/Elden-Ring-Compendium/archive/refs/heads/main.zip)。项目代码和数据在 `project/src`，地图程序、存档解析器与标记在 `runtime`。仅打包完整安装版需要额外下载 `atlas.pack`。[查看 1.01 更新内容](CHANGELOG.md)。
- **只想快速试算**　根目录的 `index.html` 是独立的单次直伤演示。解压后用浏览器打开，示例使用虚构数据。它与完整桌面版是两个入口。

## 选武器，选动作，再看伤害

左右手分别选装备、强化、质变和战灰。战斗模拟里指定目标、周目和动作，查看预计直伤、削韧及各段命中。把跳劈和后续攻击按顺序加入组合，可对比每一步与整套的结果。

![双刀跳劈](screenshots/combat.png)

![左右手配装](screenshots/build.png)

![动作组合](screenshots/sequence.png)

## 地图与存档

全图攻略和存档查漏共用地表、地下、灰城与幽影之地四层地图，进度分开保存。查漏模式只读 Windows Steam 原版存档，建议选择备份。仅覆盖已收录的固定拾取点。无需读档即可使用图鉴、配装与模拟。切换浏览器或清理浏览器数据前，请先导出备份。

![地图入口](screenshots/modes.png)

## 哪些结果还需要验证

版本 1.01 的数据快照对应本机规则 1.17.3，内部编号 11730034。图鉴共 2,845 条，其中 394 条效果部分待核，2 条效果待核。敌人图鉴的 3,222 条记录包含地区和阶段变体。伤害与异常均为参数试算，不能保证实际碰撞、连段可行性或最终取整。看见差异请通过 Issues 提供可复现的条件，勿附个人存档。

地图和页面资源源自 Fextralife，存档读取使用 [EldenRingMap](https://github.com/egormagurin/EldenRingMap/tree/48f42e570ada1dd28717d7ce56aaeb92ee14521b)。另参考 Smithbox、社区 Motion Values 表、Eldenpedia 和 Tom Clark 的 Elden Ring Weapon Calculator 等资料。第三方内容归各自权利人所有。详见[随包说明](project/src/安装包工程/使用说明.txt)。
