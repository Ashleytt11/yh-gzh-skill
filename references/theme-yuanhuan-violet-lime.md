# 元环紫绿｜公众号排版组件库

这套主题从元环智能提供的视觉参考提炼：黑色大标题、银白正文、紫色结构线、淡紫笔触重点与少量荧光绿点缀。默认用于公司研究观点、技术解读、活动发言和产品文章。长文以白底为主，深色只用于封面图或少量关键结论。

## 设计变量速查表

| 用途 | 色值 / 规则 |
|---|---|
| 主紫 | `#7158D6`，大号章节编号、标题重点与结构线统一使用 |
| 品牌点缀绿 | `#A4DF38`，用于列表圆点与短装饰线等小面积点缀 |
| 重点笔触 | 浅紫 `#EAE3FA`；底部细线 `#B39AE8`，文字沿用正文深色 |
| 黑色 | `#171717` |
| 正文 | `#34343A`；次级字 `#68686E` |
| 银白 | `#F1F1F3`、`#F7F7F8`、白色 `#FFFFFF` |
| 分隔线 | `#CBCBD0` |
| 字体 | 中文标题与正文统一无衬线：`Helvetica Neue,PingFang SC,Microsoft YaHei,sans-serif`；预览页同样适用，不使用宋体或 `serif` |
| 正文字号 | `15px`，固定行高 `28px`，段后 `16px`，细字重 `300`；加粗、笔触、居中沿用正文行高 |
| 章节标题 | `26px`，行高 `1.4`，字重 `400`，黑色 |
| 章节编号 | 独立一行的紫色 `01`（`#7158D6`），编号后不加句点；Helvetica Neue，`46px`，行高 `1`，字重 `300`，字距 `-2px` |
| 关键词下划线 | `background-image:linear-gradient(transparent 62%,#EAE3FA 62%);border-bottom:1px solid #B39AE8;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0;font-size:inherit;line-height:inherit;vertical-align:baseline;color:#171717;` |
| 圆角与阴影 | 默认直角、无阴影；以留白和线条建立层级 |

**视觉配额**：只给少量完整的关键观点、关键句或数字加淡紫色彩色笔下划线，许多段落可不标；笔触只覆盖文字底部约三分之一，跨行逐行延续，不整段铺底；不自动加粗。整篇最多 4 个深色结论块。紫色用于章节、标签和提示。避免整段底色、紫色正文或大量卡片。

## 各组件完整 HTML

### 01 全局容器

```html
<section style="max-width:677px;margin:0 auto;padding:0 16px 32px;background:#FFFFFF;color:#171717;font-family:Helvetica Neue,PingFang SC,Microsoft YaHei,sans-serif;font-weight:300;">
  <span leaf="">{{文章内容}}</span>
</section>
```

### 02 品牌刊头

```html
<section style="border-top:6px solid #7158D6;padding-top:20px;margin-bottom:28px;">
  <p style="font-size:12px;letter-spacing:3px;color:#7158D6;margin:0 0 20px;font-weight:700;"><span leaf="">元环 / AI × 人 × 创造力</span></p>
  <h3 style="margin:0 0 12px;color:#171717;font-size:24px;line-height:1.42;font-weight:900;"><span leaf="">{{文章标题}}</span></h3>
  <section style="width:80px;height:8px;background:#A4DF38;margin:18px 0 14px;"><span leaf=""><br></span></section>
  <p style="margin:0;font-size:12px;letter-spacing:1px;color:#68686E;"><span leaf="">{{作者或栏目名}}</span></p>
</section>
```

### 03 无署名刊头变体

```html
<p style="margin:0 0 22px;font-size:12px;letter-spacing:1px;color:#68686E;"><span leaf="">元环智能 · 研究与观察</span></p>
```

### 04 引言卡

```html
<section style="margin:0 0 25px;padding:17px 18px;background:#F1F1F3;border-left:4px solid #7158D6;">
  <p style="margin:0;font-size:15px;line-height:1.85;color:#303036;"><span leaf="">{{原文引言}}</span></p>
</section>
```

### 05 三段式导读（仅原稿自带且用户要求保留时使用；默认不用）

```html
<section style="padding:15px 18px 17px;margin:0 0 23px;background:#F7F7F8;border-top:1px solid #CECED2;">
  <p style="margin:0 0 9px;font-size:11px;color:#7158D6;letter-spacing:2px;font-weight:700;"><span leaf="">本文脉络</span></p>
  <p style="margin:0;font-size:13px;line-height:1.9;color:#3E3E44;"><span leaf="">01 {{看点一}}　/　02 {{看点二}}　/　03 {{看点三}}</span></p>
</section>
```

### 06 编号章节标题

参考大号数字与黑色标题的上下结构，按手机阅读比例缩放。编号独立成行，只显示两位数，不加句点；截图中的编辑光标不属于装饰。正文默认细字重 300，强调句按需要单独加粗。编号沿用 Helvetica Neue 与 `-2px` 字距。

```html
<section style="margin:42px 0 24px;">
  <p style="margin:0 0 10px;font-family:Helvetica Neue,PingFang SC,Microsoft YaHei,sans-serif;font-size:46px;line-height:1;font-weight:300;letter-spacing:0;color:#7158D6;"><span leaf="" style="display:inline-block;letter-spacing:-2px;">{{两位数章节编号}}</span></p>
  <h3 style="margin:0;font-family:Helvetica Neue,PingFang SC,Microsoft YaHei,sans-serif;font-size:26px;line-height:1.4;font-weight:400;letter-spacing:0.2px;color:#171717;"><span leaf="">{{章节标题}}</span></h3>
</section>
```

### 07 小节标题

```html
<p style="margin:29px 0 13px;padding-left:11px;border-left:3px solid #7158D6;color:#171717;font-size:16px;line-height:1.5;font-weight:800;"><span leaf="">{{小节标题}}</span></p>
```

### 08 正文段落

```html
<p style="margin:0 0 16px;font-size:15px;font-weight:300;line-height:28px;letter-spacing:0.2px;color:#34343A;text-align:justify;"><span leaf="">{{正文内容}}</span></p>
```

### 09 淡紫色彩色笔下划线

```html
<span style="background-image:linear-gradient(transparent 62%,#EAE3FA 62%);border-bottom:1px solid #B39AE8;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0;font-size:inherit;line-height:inherit;vertical-align:baseline;color:#171717;"><span leaf="">{{关键词短语}}</span></span>
```

### 10 加粗锚点

```html
<strong style="font-weight:800;color:#171717;font-size:inherit;line-height:inherit;vertical-align:baseline;"><span leaf="">{{核心观点}}</span></strong>
```

### 11 浅紫高亮

```html
<span style="background:#EFEBFF;color:#5F49C8;padding:1px 3px;"><span leaf="">{{专有概念}}</span></span>
```

### 12 深色结论块

```html
<section style="background:#171717;border-left:5px solid #A4DF38;padding:19px 18px;margin:25px 0;">
  <p style="margin:0;color:#FFFFFF;font-size:16px;line-height:1.7;font-weight:700;"><span leaf="">{{关键结论}}</span></p>
</section>
```

### 13 浅紫引语块

```html
<section style="background:#EFEBFF;border-left:5px solid #8268E4;padding:20px 18px;margin:25px 0;">
  <p style="margin:0;color:#201C2A;font-size:16px;line-height:1.7;font-weight:700;"><span leaf="">{{引用或重要论断}}</span></p>
</section>
```

### 14 旁注块

```html
<section style="background:#F7F7F8;padding:15px 17px;margin:19px 0;">
  <p style="margin:0;color:#5A5A62;font-size:13px;line-height:1.8;"><span leaf="">{{补充说明}}</span></p>
</section>
```

### 15 无序列表条目

```html
<p style="margin:0 0 11px;padding-left:6px;color:#34343A;font-size:15px;line-height:1.8;"><span style="color:#A4DF38;font-weight:800;"><span leaf="">● </span></span><span leaf="">{{列表内容}}</span></p>
```

### 16 步骤条目

```html
<section style="margin:14px 0;padding:13px 15px;background:#F7F7F8;border-left:3px solid #7158D6;">
  <p style="margin:0;font-size:14px;line-height:1.75;color:#34343A;"><strong style="color:#171717;"><span leaf="">{{步骤编号}}　{{步骤名称}}</span></strong><span leaf="">　{{步骤说明}}</span></p>
</section>
```

### 17 数字卡

```html
<section style="margin:18px 0;padding:18px;background:#F1F1F3;border-top:2px solid #7158D6;">
  <p style="margin:0 0 5px;font-size:23px;line-height:1.2;font-weight:900;color:#7158D6;"><span leaf="">{{关键数字}}</span></p>
  <p style="margin:0;font-size:13px;line-height:1.7;color:#68686E;"><span leaf="">{{数字说明}}</span></p>
</section>
```

### 18 对照摘要

```html
<section style="margin:18px 0;padding:16px;background:#F7F7F8;">
  <p style="margin:0 0 9px;color:#7158D6;font-size:12px;font-weight:800;"><span leaf="">{{对照维度}}</span></p>
  <p style="margin:0 0 7px;color:#34343A;font-size:14px;line-height:1.75;"><span leaf="">A　{{第一种情况}}</span></p>
  <p style="margin:0;color:#34343A;font-size:14px;line-height:1.75;"><span leaf="">B　{{第二种情况}}</span></p>
</section>
```

### 19 文章配图

```html
<section style="margin:22px 0 28px;text-align:center;">
  <img src="{{可访问的图片URL}}" alt="{{图片内容说明}}" style="max-width:100%;height:auto;display:block;margin:0 auto;">
</section>
```

### 20 素材待补板块

```html
<section style="margin:22px 0;padding:26px 18px;background:#F7F7F8;border:1px solid #CBCBD0;text-align:center;">
  <p style="margin:0;color:#68686E;font-size:13px;line-height:1.8;"><span leaf="">{{待补图片或视频说明}}</span></p>
</section>
```

### 21 结尾观点

```html
<section style="margin:34px 0 25px;padding:20px 18px;background:#171717;color:#FFFFFF;">
  <p style="margin:0 0 10px;color:#A4DF38;font-size:11px;letter-spacing:2px;"><span leaf="">THE TAKEAWAY</span></p>
  <p style="margin:0;color:#FFFFFF;font-size:17px;line-height:1.65;font-weight:700;"><span leaf="">{{全文结论，须忠于原文}}</span></p>
</section>
```

### 22 作者签名

```html
<section style="padding-top:15px;border-top:1px solid #CBCBD0;">
  <p style="margin:0 0 5px;font-size:13px;font-weight:700;color:#171717;"><span leaf="">{{作者名或元环智能}}</span></p>
  <p style="margin:0;font-size:12px;line-height:1.8;color:#68686E;"><span leaf="">{{仅使用已确认的职务或简介}}</span></p>
</section>
```

### 23 可选品牌尾图（仅在用户明确要求时使用）

默认不添加“加入元环智能”或其他招聘、品牌尾图。仅当用户针对当前文章明确要求时，将 `assets/yuanhuan-article-footer.png` 复制为文章输出目录中的 `brand_assets/元环智能_公众号通用尾图.png`，并在作者签名后放置：

```html
<section style="margin:22px 0 28px;text-align:center;">
  <img src="brand_assets/元环智能_公众号通用尾图.png" alt="加入元环智能，Scale your insight，Create a new generation of Specialized Model" style="max-width:100%;height:auto;display:block;margin:0 auto;">
</section>
```

### 24 关于元环智能固定尾栏

常规公司公众号文章的末尾使用这个已确认的尾栏。它是公司介绍模块，不占正文的章节编号；不要在尾栏后重复添加公司署名或「加入元环智能」招聘尾图。以下文字与联系方式是 2026-10-14 已确认版本；新稿明确提供更新时以新稿为准。

```html
<section style="margin:0 auto;padding:24px 0 4px;color:#171717;font-family:Helvetica Neue,PingFang SC,Microsoft YaHei,sans-serif;font-weight:300;">
  <p style="margin:0 0 6px;text-align:center;color:#7158D6;font-size:11px;line-height:1.5;font-weight:700;letter-spacing:2.8px;"><span leaf="">META CIRCLE</span></p>
  <section style="width:42px;height:4px;background:#A4DF38;margin:15px auto 23px;"><span leaf=""><br></span></section>
  <h3 style="margin:0 0 16px;text-align:center;color:#171717;font-size:20px;line-height:1.5;font-weight:800;font-family:Helvetica Neue,PingFang SC,Microsoft YaHei,sans-serif;font-weight:300;"><span leaf="">关于元环智能</span></h3>
  <section style="background:#F4F4F6;padding:19px 18px 16px;">
    <p style="margin:0 0 13px;color:#44444A;font-size:14px;line-height:28px;text-align:justify;"><span leaf="">成立于2026年5月，元环智能（MetaCircle）是一家聚焦人工智能基础研究与 AI for AI 的科技公司。</span></p>
    <p style="margin:0;color:#55555D;font-size:14px;line-height:28px;text-align:justify;"><span leaf="">“厚其洞见，驭其算力”（Scale Insight, not just Compute），元环致力于研究能够理解、预测并探索设计其他 AI 模型的“元模型”（Meta-Model）。其核心思路是从不同模型架构、训练配置和实验表现中学习规律，让AI不仅能够执行既定研发任务，也能进一步参与模型预测、实验选择与架构设计。</span></p>
  </section>
  <p style="margin:25px 0 5px;text-align:center;color:#7158D6;font-size:11px;font-weight:800;letter-spacing:1.2px;"><span leaf="">Media/Investors Inquiry</span></p>
  <p style="margin:0;text-align:center;color:#55555D;font-size:13px;line-height:1.7;overflow-wrap:anywhere;"><span leaf="">ruamruan@meta-circle.com</span></p>
</section>
```

代码块、行内代码、GIF 处理沿用 `references/common-components.md`，但把主色换为 `#7158D6`，强调绿换为 `#A4DF38`。

## 完整文章模板骨架

1. 全局容器 01。
2. 品牌刊头 02；无署名时使用 03。
3. 原文开篇引言 04；不因篇幅或章节数自动添加导读 05。
4. 每个 `##` 使用 06，按出现顺序编号 01、02、03，不加句点；大号紫色编号独立一行，下方接黑色标题；`###` 使用 07。无序列表圆点用小面积品牌绿。章节之间只靠留白区分，不加横线。
5. 正文默认 08 + 09；按语义少量使用 10–20。图片保留在对应章节；若用户允许，可放在引出图片主题的段落后。
6. 只有原文存在明确收束观点时使用 21。若原稿有个人署名，可在末尾保留一次 22；常规公司公众号文章最后接 24，不再另加公司署名。23 仅在用户针对当前文章明确要求时添加。

## 文章类型 → 组件组合配方

| 文章类型 | 核心组件 | 点缀组件 |
|---|---|---|
| 研究观点 / 深度分析 | 02、04、06、08、09、21、24 | 12、13、17、19 |
| 技术解读 / 教程 | 02、06、07、08、16、19、24 | 14、17、通用代码块 |
| 产品与案例 | 02、04、06、08、15、17、19、24 | 18、13 |
| 人物访谈 / 发言整理 | 02、04、06、08、13、19、24 | 12、14、22 |
| 数据与报告 | 02、06、08、17、18、19、24 | 12、通用表格 |

## Markdown → 组件映射规则

| Markdown | 使用组件 |
|---|---|
| `# 标题` | 02 |
| 文首 `> 引言` / 第一段导语 | 04 |
| `## 章节` | 06，按顺序用不带句点的两位数编号，编号与标题分两行 |
| `### 小节` | 07 |
| 普通段落 | 08；确有值得停顿的完整观点时可加一处 09，其他段落不标 |
| `**加粗**` | 10；专有概念可用 11 |
| 非文首 `> 引用` | 13；全文最关键结论可用 12 |
| `- 列表` | 15 |
| `1. 步骤` | 16 |
| 独立关键数字 | 17 |
| 明确 A/B 对照 | 18 |
| `![说明](URL)` | 19；无说明时不额外生成可见图注 |
| `【插图待补】` | 20 |
| 代码块 / GIF / 行内代码 | 通用增量库 |
| 末章明确结论 | 21，然后 24；原稿有个人署名可在尾栏前加入 22 |

所有图片应使用实际可访问的素材链接；本地相对路径只适合本地预览。公众号编辑器中仍需上传图片并替换成平台素材。
