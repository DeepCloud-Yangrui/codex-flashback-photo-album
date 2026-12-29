# 童年动画的直闪相册

把原创故事或选定作品拍成一组旧数码相机风格的片场照片。每页只抓一个快门时刻，先让人认出谁在场、发生了什么，再用近处闪光和远处环境光塑造现场感。

## 安装

在 Codex 可发现的个人 Skill 库中执行以下命令。

```sh
git clone https://github.com/DeepCloud-Yangrui/codex-flashback-photo-album.git flashback-photo-album
```

选页、设计拍法和撰写提示词可以只做文字方案。生成或修改静照需要能调用 ImageGen 的 Codex 环境。仓库未附第三方图集，使用自己的角色、场景和已获授权的摄影参考即可。

## 从试拍到交付

> 用 $flashback-photo-album 为我的故事做一册 18 张横向照片。两个修表学徒在停电的钟楼里找回走失的猫。沿用附件中的人物造型，先给我看 4 张试拍。

1. 先确定最值得按下快门的事件，首批交付 4–5 张独立横图。
2. 逐页核对人物、动作、道具和明暗。指定返修时仅改相应页面，保留旧版。
3. 确认整批后再补余页。入选样片计入总数，常规成册为 15–30 张。

例如，上面的 4 张样片全部入选并获批准后，还需要 14 张。

## 可选的曝光检查

需要比较参考图和样片的亮度变化时，使用 Python 3 和 Pillow，在技能目录运行以下命令。

```sh
python -m pip install Pillow
python scripts/compare_light.py --pair "参考图.jpg" "样片.png" --json
```

命令只读取图片，给出灰度中位数、暗部占比和高亮分布。可重复传入 `--pair` 对照连续页。曝光数字不能代替人物、动作和构图审核。

[选页方法](references/series.md) · [摄影参考与出处](references/look.md) · [逐页审核](references/audit.md) · [现场质感修复](references/realism.md)
