# 个人学术主页设计原则

2026-12 首页改版时总结。下次改这个站，或给别的项目做主页时，可以直接照着用。

## 参考对象

| 主页 | 值得学的地方 |
|---|---|
| [Jon Barron](https://jonbarron.info/) | 每篇论文占一行：左边缩略图，右边依次是标题、作者（自己加粗）、斜体的会议和年份、`project / arXiv / code`，最后一句话说明。版心约 800px，字号小，行距紧 |
| [Yinyu Ye](https://web.stanford.edu/~yyye/) | 研究方向写成"方向：代表作 A、B、C"，代表作直接在正文里链出去，不用标签 |
| [Stephen Boyd — Books](https://web.stanford.edu/~boyd/books.html) | 书放封面：约 150px 的封面在左，书名、作者、出版社和年份在右 |
| [Jürgen Schmidhuber](https://people.idsia.ch/~juergen/) | 约 110px 的缩略图和段落交替排列，正文里嵌大量链接，正文本身就是目录（密度上限，不必学到这个程度） |

另一类参考是 AI 公司和实验室的网站，比如 [Sakana AI](https://sakana.ai/)（东京）：

- **一个符号，一种颜色**：黑色字标加一条单笔画的红色小鱼，全站除了黑白只有这一抹红，像盖了一枚印章。
- **动效来自理念**：首页是一群线描小鱼在游动，对应它们的研究方向（群体智能、进化）。动效本身就在讲研究，不是装饰。
- **留白很大**：首屏几乎只有字标、一句话和两个按钮。
- **研究文章**：单栏约 820px；标题用细体，下面是灰色日期和"日本語版はこちら"（双语切换）；每篇文章配一张大插图作为封面。
- **文章列表**：顶部是分类标签（All / Research / Product …），每篇是标题、日期、封面和 read more。

对个人主页能借鉴的：一个属于自己的小符号（比如金色的印章式标志，同时用作 favicon）；如果要做动效，只做一个和研究相关的；笔记多了以后，加封面图和分类标签；中英文笔记可以做双语切换。不该学的：公司官网那种大面积空白的首屏（个人主页要信息密度），以及英文两端对齐（容易出现难看的大空隙）。

前面几个学术主页的共同点是：没有大留白，没有卡片、圆角标签、横幅、渐变或滚动动画。密度来自窄版心、小字号、紧行距，以及"缩略图加文字"的行式排版。

## 版式

- **单栏，正文宽 ≤ 800px。** 一行 65–90 个字符。1200px 宽的版心是最常见的错误。
- **衬线正文用 17px**（衬线体同字号看起来比无衬线体小，16px 偏小），行高约 1.55，段落间距约 8px，节标题上方约 36px。
- **两侧留白是版心窄带来的，不是浪费**：大屏幕上两边空着是正常的（Barron、Ye 都这样）。不要为了填满屏幕把版心拉宽，否则一行太长，读到行尾很难找回下一行开头。
- **顶部**：左边是名字和两三行自我介绍，再加一行文字链接 `Email / GitHub / X / LinkedIn / arXiv`；照片放右边，约 170px。手机上照片移到名字上方。
- **条目行**：缩略图放在固定的 16:9 框里（宽 192px，`object-fit: cover; object-position: top`），这样竖版的 PDF 首页和横版的 slides 能对齐。右边依次是标题（链接）、作者、斜体的出处和日期、`/` 分隔的链接行，最后可加一句话说明。
- **论文的图要放大**：如果图本身就在讲结论（比如相图、轨迹），用 `pub-card--wide`，宽 360px、比例 2:1，图上的字才看得清。Talks & Notes 的封面只是用来认出是哪份材料，192px 就够了。
- **缩略图只给论文**：论文用真正有内容的图（如 Adam 的相图动画）。Talks & Notes 不放缩略图（PDF 首页大多只是白底标题，信息量低），每条一行：标题链接、日期右对齐，下面一行是斜体的场合加一句说明。
- **没有缩略图的列表**（教育、助教、Talks & Notes）：每条一行，日期右对齐，用小号字。
- **名字下的一句话**："A thinker and a doer."，斜体、次要文字色。
- **Now**：一行，前面是小号日期，写最近在做什么，结尾是邀请 "Big question ahead, always happy to connect: book a research chat."。几个月更新一次，记得改日期。
- **引用**：论文的链接行里有 "BibTeX"，点一下复制（条目在 `theme/citations.ts`）。笔记默认不给引用，值得引用的在 frontmatter 加 `cite: { year: 2025 }`，文末会出现 "Cite this note" 和 BibTeX。
- **分区首页**（Notes、Inspiration）：先列条目，再是"Bingran's Meditations 李炳然的沉思录"，中英文左右并排（手机上上下排），原文一字不改，只删掉和标题重复的欢迎语和提示框。
- **单篇笔记页（参考苏剑林的科学空间 kexue.fm）**：
  - 没有左侧栏。正文栏和其他页面一样居中，宽 820px，切换页面时内容不移动。
  - 右侧留白放一个侧栏：**上面是本分区的其他笔记，下面才是本文目录**（`theme/components/SectionNotes.vue`）。同一分区的笔记列表长度固定，放在最上面就不会因为某页有没有目录而上下跳动。
  - 侧栏在屏幕宽度 ≥ 1260px 时显示（宽 180px）；更窄时所有页面一律不显示。**桌面端不使用 VitePress 的 "Content" 下拉条**：它只在有标题的页面出现，会让内容在页面之间上下跳动。
  - 原则：页面之间切换时，任何元素都不应该因为内容不同而改变位置。
  - 标题上方加一行元信息：`Notes · Updated <日期>`（`theme/components/DocMeta.vue`）。页面底部的 Updated at 和上一篇/下一篇链接去掉。
  - 标题自动生成：Notes 和 Inspiration 下的页面一律用文件名（或 frontmatter 里的 `title`）当标题；其他页面如果第一行是 `# 标题` 就用它（`config.mts` 里的 `transformPageData`）。
  - 实现时踩过的坑：CSS 选择器写 `.VPDoc .container > .content`，不要写 `.VPDoc .content`，后者会误伤目录栏里的 `.content`。右栏是绝对定位的，要加 `z-index`，否则会被全宽的正文盒子盖住，点不了。
- **顶部导航进入的页面（Home、Publications、Inspiration、Notes）共用同一栏**：都用 `pageClass: academic-page`，关掉 sidebar 和 aside，正文居中、最宽 820px、起始高度相同，切换标签时内容不跳动。Notes 和 Inspiration 的首页没有侧边栏，所以要在页面里列出全部笔记的链接。单篇笔记页保留侧边栏和目录，作为阅读模式。
- **板块顺序**：简介 → Research → Publications → Education → Talks & Notes → Teaching → Misc。
- **只上过课的老师**放在 Education 对应学校下面，作为一行小字（"Also learned X from …"），不放进开头的简介。
- **首页隐藏标题旁 hover 出现的 `#` 锚点**：改过标题字号或间距后，它和标题对不齐，首页也用不到。

## 字体与颜色

- **正文用衬线体**：Source Serif 4，通过 `@fontsource-variable/source-serif-4` 自托管。不要引 Google Fonts，国内打不开。
- **全站只用一种正文字体**：导航、搜索框、右侧栏、日期、页脚都用 Source Serif 4，和正文统一。导航和页脚把光学尺寸固定在 20（`font-variation-settings: 'opsz' 20`），导航字 14px：14px 时会自动切到说明文字的字形，偏宽、对比低，看起来发扁。另外只有字标用 Quicksand。Inter 不再被用到，也就不会下载。
- **导航栏左上角的站名**也用衬线体加普鲁士蓝，和首页名字一致。
- **中文名用系统宋体**：`Songti SC` / `STSong` / `Noto Serif SC`，不下载中文字体，否则体积太大。
- **颜色**：底色和正文颜色要中性，蓝色只用在标题和链接上，金色只做点缀。普鲁士蓝和金是一对：蓝是文字，金是标志。
  - 浅色模式：暖白纸色 `#FCFBF8` 配近黑 `#1B1B1A`。深色模式：中性灰黑 `#151514`。
  - 标题用普鲁士蓝 `#003153`（深色模式 `#A9CBE8`），链接用 `#1B5E8A`（深色模式 `#8DB8E0`）。
  - **全站统一**：所有页面（不只首页）的标题都是普鲁士蓝，h2 下面都有一条金色短横线，链接只变色、hover 时才加下划线（`style.css` 里的 `.vp-doc` 规则）。笔记的标题自动用文件名时，正文里原来的 `#` 标题降一级显示，避免出现两个一样大的标题。
  - 改了 h2 的内边距之后，要把 VitePress 的 `.header-anchor` 的 `top` 归零，否则 hover 时出现的 `#` 会和标题错位。
  - 金色和标志同色：`--gold` `#A8832F`（深色 `#D9B35A`），用在中文名、节标题下的短横线、提示框底色；小字（作者列表里自己的名字）用更深的 `--gold-text` `#8F6E22`，保证对比度 ≥ 4.5。原来的赭橙 `#B8692A` 已经全部换掉。
  - 教训：底色、正文和链接全都用蓝的话，链接和正文分不清。原先的浅蓝底配深蓝字就有这个问题。
- 链接平时不加下划线，hover 时才显示。

## 标志：金色无穷蛇

- **形**：一条蛇盘成横向的 ∞，头在左上、朝向中心，尾巴近乎封闭。毛笔笔触：一枚固定角度的椭圆笔尖沿路径盖印，往下的笔画重、往上的轻，尾巴出锋；交叉处头所在的半段压在上面。
- **意**：∞ 是永恒，也是数学的无穷。尼采《查拉图斯特拉》里蛇与鹰宣告"永恒轮回"；《朝霞》第 573 节说"不能蜕皮的蛇会死亡"，对应持续学习。金色代表智慧。
- **用法**：日常（导航栏名字旁、浏览器图标）只用平涂版：浅色 #A8832F，深色 #D9B35A，图标 #9A7726。浓淡/飞白的毛笔版（`snake-brush*.svg`、`snake-ink.svg`）只在大尺寸展示，缩小后看不出浓淡。
- **位置**（学 Sakana：最简洁的版本放最显眼处，大图只在特定场合）：导航栏和浏览器图标用平涂版；社交分享卡片 `share-card.png` 用浓淡版加名字；Inspiration 页末尾用浓淡+飞白版，像落款的印章，配尼采原句。版本已固定，不再改形。
- **使用规则**：
  - 64px 以下只用平涂版；浓淡、飞白至少 200px 宽才看得出，只做大图。
  - 不改形、不旋转、不拉伸、不加描边阴影；颜色只用上面几个金色，不做蓝色版（蓝色 ∞ 像 Meta）。
  - 四周留白至少等于蛇头的宽度；放在名字左边，图形高度约为名字字高的 1.3 倍（导航栏 19px 配 17px 字）。
  - 浅色背景用古金，深色背景用亮金；不放在照片或花哨背景上。
  - 理念与出处见 `brand/理念.md`（自用，不发布到网站）。
- **字标**：名字用圆润的几何无衬线 Quicksand 700（自托管，学 Sakana 的 "sakana.ai"），金蛇放在名字**前面**。导航栏和页脚用同一个组合；正文标题仍是衬线体。
- **全站出现的地方**：
  - 导航栏（字标）、浏览器图标、分享卡片。
  - 页脚：学 Sakana 的公司式页脚，一条细线，左边字标 + Ithaca, NY + ©，右边 Email / GitHub / X / LinkedIn。GitHub 从导航栏移到这里。联系方式在首页和页脚顺序一致：邮箱、GitHub，社交媒体放最后；不放 arXiv。
  - 笔记末尾的结束符（像杂志的 ∎），笔记里的 `---` 分隔线换成居中的小金蛇、两边各一段细线（书籍排版的花饰，加线更容易认出是分隔）。两者用 CSS mask 画，自动跟随金色和深浅模式；首页等顶层页不加结束符。
  - 404 页：浓淡大图 + "This page has shed its skin. 这一页已经蜕皮了。"
  - 首页末尾（Miscellaneous 之后）：飞白版 + 《朝霞》第 573 节全句（蜕皮 = 适应，"不再是心灵" = 失去可塑性，和研究直接相关）。
  - Notes 和 Inspiration 页末尾：**金蛇盘日**（`<SunSeal />`，`components/SunSeal.vue`；静态图 `sun-seal.svg` / `sun-seal-dark.svg`，动态用 `sun-seal-live*.svg`）+ 《论馈赠的美德》"一轮金色的太阳，围着它的是知识之蛇"（中文用"知识"，便于传播）。太阳以整条蛇为中心、比蛇小；太阳本身留白，四周淡金晕染（烘云托月），毛笔光芒上长下短，长短对比拉大，伸出日轮外最短约 2.4、最长约 28（viewBox 单位，日轮半径 30）；和蛇环齐平的左右两侧不放光芒（只会从一边露出来，不对称），左上、右上两道斜向的光芒保留并都画长，左右平衡；两环越出日轮。由 `brand/make_sun.py` 生成。只用于大尺寸。
  - 动态：静止时蛇和太阳不动，只有光芒绕日轮起伏（4.8s 一圈的波，0.62–1.1 倍）。第一次进入视野、鼠标悬停或点击时呼吸一次（4.2s）：吸气时光晕放大到 1.12、光芒的根部随日轮外移，从顶部开始一波伸长到 1.5 倍、加粗到 1.35 倍、蛇放大 3.5%，同时到顶；呼气时平缓回到静止（光晕和蛇不缩到比静止更小，光芒只略短一点到 0.85 倍再回来，避免突兀的转折）。不做上下浮动和投影（蛇盘着太阳，不是浮在上面）。SVG 在接近视口时才加载；减弱动态效果、无 JS 时显示静态图。
- **搜索框**：只写 "Search"，不加提示词。
- **研究交流按钮**（学 Sakana 的 "Talk to our team"）：导航栏最右边 "Book a research chat"，链接到 Google Calendar 预约页；手机菜单里是整行按钮。只谈研究：强化学习、持续学习、优化器。按钮用普鲁士蓝实心，是全站唯一的实心按钮。
- **文件**：`docs/public/brand/`，由 `brand/make_assets.py` 生成（需要 `pip install shapely`）。改形状改参数重跑，不要手改 SVG。
- **试过放弃的**：木刻鹰与蛇（细节多、缩小糊、像徽章）、实心剪影蛇（不直观）、长条形（不紧凑）、渡鸦（缩小后像普通小鸟）、蓝色 ∞（撞 Meta）。

## 文字（避免"人机感"）

- 不写套话："My research interest focuses on…"、"I am very proud / fortunate / privileged to…"。直接写在做什么。
- 不写口号和对仗：比如 "A thinker and a doer."、"X disciplines the mind; Y sets it free."。
- **开头只写两句**：第一句写事实（我在哪、做什么），第二句写一个长期目标或观点。不解释概念，不论证。参考：Clare Lyle "I'm a research scientist at DeepMind, where I work on reinforcement learning and representation learning."；Shibhansh Dohare "...working on continual and reinforcement learning. My long-term research goal is to understand how our minds work."；Chris Olah "I work on reverse engineering artificial neural networks into human understandable algorithms."。越厉害的人写得越短，深度靠论文体现。
- 不要照搬别人的招聘文案或宣言（比如某公司的 AGI 口号），要写自己的观点。
- 不用 "Operations Research" 这类外行看不懂的头衔，先写问题。
- 自我介绍要轻松、简短、自信，像跟人聊天时介绍自己，不要像在写申请文书。不要拿某一篇论文当自我介绍的主角，论文放在 Publications 里就够了。
- 写具体的东西，不写抽象的东西。"why the algorithms we use to train neural networks work" 比 "through the lens of information, physics and computation" 好。
- 导师和合作者直接写名字，不加感激的形容词。
- 研究兴趣写成一个大问题（这里是"AGI 在 scaling 之外还缺什么"），再拆成几个具体方向：学习算法、持续学习与架构、强化学习与自我提升。不要写成一串互不相关的关键词。
- 研究方向列表要和正文、论文对得上，不要放没有任何作品支撑的关键词。

## 增加密度的真实来源

内容少的时候，不靠排版去"撑"，而是把已有的东西摆出来：slides、读书会讲义、课程项目、报告，都可以放进 Talks & Notes，用 PDF 首页当封面。

```sh
# 生成封面缩略图（需要 poppler：brew install poppler）
pdftoppm -f 1 -l 1 -singlefile -jpeg -jpegopt quality=82 -scale-to-x 480 -scale-to-y -1 docs/public/X.pdf docs/public/thumbs/X
```

不要把含成绩单的 PDF（如 `BingranLi_CV&TSR.pdf`）挂到首页。

## 技术

- 不需要换框架。VitePress（Vite + Vue）只负责把 Markdown 渲染成静态页面，样式全靠 CSS 控制。要做交互效果时，写成 Vue 组件嵌进 Markdown 即可。
- 首页内容：`docs/index.md`。样式：`docs/.vitepress/theme/style.css`。字体在 `docs/.vitepress/theme/index.ts` 里引入。
- CI 用 `pnpm install`（frozen lockfile），加依赖后必须同步更新 `pnpm-lock.yaml`。本地 `node_modules` 是用 npm 装的，pnpm 会报 store 冲突。做法是把 `package.json` 和 `pnpm-lock.yaml` 复制到一个临时目录，在那里运行 `pnpm add <pkg> --lockfile-only`，再把两个文件复制回来，然后在本地运行 `npm install`。
- 花哨效果的原则：最多只做一个，而且要和研究内容相关（比如可交互的 loss landscape），不做通用的粒子背景或 3D 装饰。

- **链接色**：`#134F7C`，比原来的 `#1B5E8A` 深一档，不再显得淡；仍和标题的 `#003153` 拉开距离。
- **页面顶部**：导航栏到第一行内容 36px（主题默认 48px，再加首页原来的 28px），右侧栏同步上移。
- **字号**：所有页面正文都是 17px。首页行高 1.55（密），笔记和分区页 28px（适合长读），列表项和段落同一行高，项间距 4px。标题：顶层页 h1 32px，笔记 h1 28px，h2 都是 24px。
- **导航栏**：学公司网站，矮而安静：高 52px（主题默认 64px），菜单字 14px，字标 17px 配 19px 高的金蛇，搜索框和预约按钮约 30px 高。
- **文字三层灰度**：正文 `#1B1B1A`、说明 `#42413D`、日期和元信息 `#66645F`，对比度约 17 : 10 : 6（深色模式 `#E8E6E1` / `#C2BFB8` / `#9A978F`）。层次要保留，但最浅一层也要过 4.5:1。链接（学校、人名）保持蓝色，悬停才有下划线。
- **字体渲染**：关掉主题默认的 `font-smoothing: antialiased`，让 Mac 按系统默认渲染，衬线字不再发虚。字重保持常规 400，没有加粗。
- **日期**：列表右侧的日期和 Now 前的日期 0.9rem（约 14.4px），笔记顶上的"Updated…" 14px。比正文小一档，但不要再小。
- **链接**：全站一个规则，平时无下划线，悬停出现下划线（正文、页脚、笔记顶部、右侧栏都一样）。导航栏菜单例外，悬停只变色，和公司网站一致。
- **笔记排序**：学 Lilian Weng 和科学空间，按时间倒序，最新的在上面，日期在右边（"Nov 2025"）。日期取每篇 frontmatter 的 `created:`（Obsidian 自动写的字段）。目录页和右侧栏用同一份数据（`theme/sections.data.mts`），自动排序；新笔记只要写上 `created:` 就会排到正确位置。
