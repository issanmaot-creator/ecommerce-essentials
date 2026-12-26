# 使用案例 · 开店前的四个小问题

[返回项目首页](../README.md)

以下输入全部虚构。先在项目根目录打开终端。每个案例都附有现成的 JSON 文件，复制命令即可试跑。macOS 和 Linux 可直接使用下方命令。Windows 请在命令提示符中把 `python3` 换成 `py -3 -X utf8`。

## 01　上期没有销售，今天卖了 75

**问题**　上期总额为 0，本期为 75。能说增长了 100% 吗？

[查看输入](examples/first-sale.json) · [销售额对比说明](../sales-basics/SKILL.md)

```json
{"previous":0,"current":75}
```

```sh
python3 -B sales-basics/scripts/check.py < docs/examples/first-sale.json
```

```text
差额：+75
变化率：不计算（上期为 0）
```

**怎么读**　可以说“本期比上期多 75”。上期为零，增长率的分母也为零，不能写成增长 100%。如果上期数据还没拿到，请先补数，别填 0。

## 02　设计交来一张竖图

**问题**　图片宽 1080、高 1350 像素，是否符合这次约定的 4:5？

[查看输入](examples/portrait.json) · [商品图检查说明](../photo-basics/SKILL.md)

```json
{"width":1080,"height":1350}
```

```sh
python3 -B photo-basics/scripts/check.py < docs/examples/portrait.json
```

```text
宽高比为 4:5。
```

**怎么读**　宽高比符合这次的约定。要检查杯把有没有被裁掉，还需要实际看图。给看图助手附一张脱敏图片，可以这样问：

> 请看这张杯子的商品图。杯身和杯把是否完整？背景有没有盖住轮廓？请指出看不清的文字位置，不要猜字。

## 03　六项任务，晨会上怎么报

**问题**　把任务名和负责人去掉，只保留状态，可以直接读出一段进度摘要吗？

[查看输入](examples/standup.json) · [晨会简报说明](../daily-brief/SKILL.md)

```json
{"tasks":["完成","完成","待办","进行中","完成","进行中"]}
```

```sh
python3 -B daily-brief/scripts/check.py < docs/examples/standup.json
```

```text
共 6 项，完成 3 项，进行中 2 项，待办 1 项。
晨会摘要：还有 3 项任务未完成。
```

**怎么读**　进行中和待办合计 3 项。每个任务写一个状态，只接受“完成”“进行中”“待办”。写成“已完成”会触发格式提示。

## 04　清单里的 JPG 在哪几行

**问题**　设计给了六个格式标签，大小写不一致。只想找标签写成 JPG 的行。

[查看输入](examples/formats.json) · [图片格式筛选说明](../asset-filter/SKILL.md)

```json
{"format":"JPG","items":["jpeg","JPG","png","jpg","WEBP","JpG"]}
```

```sh
python3 -B asset-filter/scripts/check.py < docs/examples/formats.json
```

```text
匹配行号为 2、4、6，共 3 项。
```

**怎么读**　从第 1 行开始计数，忽略字母大小写。这里按标签拼写匹配，所以第 1 行的 JPEG 没有选中。脚本不扫描目录，也不检查文件的实际编码。

## 常见问题

| 遇到的情况 | 处理办法 |
| --- | --- |
| 运行后一直没有结果 | 单独运行检查脚本会等待输入。确认命令包含 `<` 和后面的 JSON 路径。 |
| 提示找不到脚本 | 请从含 `demo.py` 的项目根目录执行本页命令。 |
| 提示输入无效 | 对照示例检查字段、英文双引号与数组，确保文件使用 UTF-8 无 BOM 编码。不要多写说明字段或重复的键。 |
| 想换成自己的数据 | 在本地另存 JSON，改用自己的文件作为标准输入。保留示例的字段名。 |

[返回项目首页](../README.md)
