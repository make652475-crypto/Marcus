---
name: atoms-case-prompt-builder
description: 为 Atoms 的 case 库 / 模板库设计一个应用，并写出能直接发给 Atoms 的分阶段搭建提示词（附高保真样稿截图、写死的种子数据、中文验收清单和修复模板）。当 用户 说"做一个 case""给我几个创意""写提示词""Atoms 模板""automation case""出一套完整方案"时使用；也适用于他自己日常要用的内部工具（如达人发布验收台）。
---

# Atoms Case 提示词搭建法

产出物固定为三样：**样稿截图** + **方案文件（分阶段英文提示词 + 中文要点 + 验收清单）** + **聊天里一段简短的中文说明**。

---

## 1. 先定创意（最容易翻车的一步）

一次给 3–5 个，**排好序并说明理由**，等 用户 选定再往下做。每个创意都要过这几条：

| 要求 | 反面教训 |
|---|---|
| **常见、实用**：大家天天在用，会去搜模板的系统 | Departures（机场翻牌屏 × 客服工单）被评"不实用、不常见"。为了创意硬套比喻不行 |
| **创意来自产品核心功能本身**，最好看的那一幕就是主要操作 | 不加和产品无关的通用特效 |
| **不依赖公司内部数据或私有后端**，别人 remix 后能直接跑 | Builder City 要接 Atoms 全站实时数据，做不了 |
| **数字必须有真实出处**，否则写成虚构公司自己的数据 | "行业平均 47 小时回复"是二手转引数字；能查到原始出处的 HBR 2011 结论是 42 小时，研究对象是美国公司。写进 case 前必须核实来源并标注 |
| **看不见的功能要演出来**（自动化、实时联动） | 自动化默认在后台跑，访客看不到 → 用流程图动画、「Send a test lead」、分屏自动演示 |
| **能用上 Atoms 卖点**：Race Mode、Atoms Cloud（登录 / 数据库 / 实时 / 定时任务）、内置 AI、Stripe、SEO Agent、Deep Research | |

用户 说"通用版本"时：做成谁都能用的产品，用模板入口覆盖多种场景（例：Pagewatch 首页放 6 个模板）。
用户 说"马上就能用"时：从他的 KOL 工作流出发，做内部工具。**里面会有真实达人数据，不要直接发布到公开的 case 库。**

---

## 2. 视觉：先做样稿，再写字

纯文字描述管不住 AI，Crewbase 就因此被评"像十年前的国企管理系统"。所以：

1. **写 HTML 样稿**，放在 `Documents/<Case>/mockups/`，用真实的种子数据来画（数字要和方案里的一致）。
2. **用无头 Chrome 渲染成 PNG**（2 倍分辨率），渲染完**自己看一遍截图**，修好重叠、换行、空栏、数字对不上的地方再交出去：
   ```powershell
   $c="C:\Program Files\Google\Chrome\Application\chrome.exe"
   Start-Process -FilePath $c -ArgumentList @("--headless=new","--disable-gpu","--hide-scrollbars","--user-data-dir=$env:TEMP\shot","--force-device-scale-factor=2","--window-size=1440,900","--virtual-time-budget=10000","--screenshot=$d\x.png","file:///C:/.../x.html") -Wait -WindowStyle Hidden
   ```
3. 提示词里写 "I attach screenshots… match them closely"，提醒 用户 发 P1 时一起附上截图。
4. 头像在样稿里可以用 randomuser.me 临时占位，但要说明：**正式版必须换成 AI 生成的虚构人物**（有肖像权风险）。

**风格经验**
- 默认是简洁高级的 SaaS 风格：白底、细线分隔、单一强调色、每屏只有一个主按钮、颜色只给数据
- 用户 要"创意 + 美术"时可以大胆一些，但要好看：Risograph 孔版风被评"丑"；参考 Canva 风格（明亮渐变、粉彩卡片、贴纸点缀、Plus Jakarta Sans 粗体）通过了
- 每个 case 的风格要拉开差异，别撞脸
- 酒店官网、客户端页面这类"别人的品牌"可以比后台更暖

### 2b. 动效 / 交互首屏：先做能跑的原型，把代码交给 Atoms

纯文字规格写不出好动效：RoastMyUI 的胶卷首屏用文字描述改了 5 轮（胶卷 → 片夹 → 透视胶卷 → 弧形作品带），每次都是"效果不尽人意"。后来改成下面的做法才通过：
1. 在 `Documents/<Case>/prototype/` 写一个**单文件 HTML 原型**，交互真的能跑（悬停、拖动、惯性、开场动画、转场），用的是正式素材或者接近正式的素材
2. 用无头 Chrome 截**静止 + 悬停**（以及开场动画中间帧）几张图，自己逐张看过；截图前等动画放完，否则截出来缺元素（"下划线被删了"就是这么误会的）
3. 把原型代码另存一份 `<name>-code.txt`（Atoms 不收 .html）
4. 提示词开头写："Rebuild … to match the attached screenshot(s) and the attached working prototype (<name>-code.txt = full HTML). Reuse the prototype's code directly — layout, … and the hover logic. Keep every other page … unchanged."，后面再写布局、动效时间轴、悬停规则、质量要求、Done criteria
5. 用户 有参考站（如 motionsites.ai、Folio）时，先拆解参考站为什么好看（几何结构、透视、物体有没有厚度），再照它的结构做，不要在原结构上调参数
6. 悬停判定只算鼠标真的压在物体上（RoastMyUI 出过"鼠标在旁边空白处也停转放大"的 bug）

---

## 3. 方案文件结构（`<Case>_Build_Plan.md`）

```
# <Name> 完整搭建方案（Atoms）
> 一句话定位 · 样稿路径 · 用法（每个 Phase 单独发、附截图、中文不要粘进 Atoms）

## 0. 总览
  演示公司（虚构名字 + 城市 + 币种）、演示主线（3–6 步）、5 秒钩子、覆盖的 Atoms 卖点
## 1. 分阶段路线图（表格：Phase | 内容 | 模式 Race Mode/普通）+ 执行守则 + 最关键的一步
## 2..N. 每个 Phase：
  **中文要点**（3–6 条）
  ```text  英文提示词  ```
  ### 验收清单（中文 checkbox，写具体数字）
## 修复模板（英文，可直接复制）
## 关键数据速查（表格）
```

一般拆成 4–7 个 Phase：P1 设计系统 + 外壳 + 数据 + 种子 + 核心页面（用 Race Mode）→ P2/P3 真正的后端能力（引擎 / 实时 / AI）→ 最后一阶段做官网、定价、SEO 工具页。

---

## 4. 英文提示词写法

### P1 骨架
```text
# <Name> — Phase 1 of N: <scope>

You are building "<Name>", <one-paragraph product description>. The project is built in N phases; build ONLY this phase, but design data and components so later phases plug in without refactoring. All UI copy in English.

Visual reference: I attach N screenshots (…). Match their layout, spacing, typography and colours closely. Avatars are placeholders.

## Part A — Design system
### Never do these
- (具体禁止项：彩色侧栏、斑马纹、卡片套卡片、KPI 图标卡、大写表头、多个实心按钮、emoji、渐变背景…)
### Tokens
- 每个颜色写色号；字体名 + 字重 + 字号；圆角；阴影（写完整 CSS 值）；动效时长与曲线；prefers-reduced-motion
### Components
## Part B — Shell / layout
## Part C — Pages（每个页面写到交互细节：悬停、拖拽、空状态、加载、失败、撤销、键盘、手机端）
## Part D — Data model（表名 + 字段）
- Derived values / status：写在一个共享函数里，规则按顺序写死
## Part E — Seed data
- 精确到每一笔；日期全部写成相对今天；Reset demo data；写明自检数字（Expected results: …）
## Done criteria
- 3–5 条可验证的结果（带具体数字）
List what you built and anything you could not complete.
```

### 后续 Phase 开头固定写
```text
Ground rules: keep Phases 1–(N-1) working. Do not restyle or rename existing components, routes or data fields unless this prompt says so. Reuse the design system, the central permissions module and the derived-values module. All UI copy in English.
```

### 每次都要写进去的规则
- **单一事实来源**：状态和派生数字只在一个共享函数里计算，所有页面都调用它。
- **真后端**：抓取、定时任务、AI、支付都在服务端执行；前端只展示服务端记录的结果，不用前端计时器伪造动画。需要实时联动时写 "broadcast in real time (Atoms Cloud realtime), every open page reacts without reload"。
- **能力缺失时的降级方案**，必须明确标注，不能假装能用：
  - Stripe 没配置 → 应用内的 "Demo checkout — no real money moves"，调用和 webhook **同一个**处理函数
  - 邮件没配置 → "Simulated send"
  - 收不了邮件 → "Forwarding isn't available yet — paste instead"
  - 定时任务需要演示 → 提供 "Fast-forward time" 按钮
- **失败 ≠ 没变化 / 通过**：超时、被拦截、找不到区域，都单独记成失败状态。
- **AI 约束**：只能用提供的数据，不许编造金额、日期、承诺；每个字段要附原文依据；不确定的标 "Please confirm"；输出可编辑，并标注 AI 生成；邮件草稿生成后要校验里面的链接。
- **权限**：集中在一个模块里管理，敏感值在服务端过滤，不能只在界面上隐藏。
- **演示工作区不加付费限制**：演示数据工作区默认开通全部功能，否则会被免费版限制锁住（Crewbase 出过这个问题）。
- **数据要虚构**：公司名不能出现 DeepWisdom 等真实名称；用 `.example` 域名；不放虚构的用户评价或客户 logo。
- **自动化 case**：case 自带"会自己变化"的演示数据源（例：/demo-sites/ 由定时任务修改内容），再加上手动触发入口（Demo controls / Send a test lead）。
- **营销首屏**：写成上下堆叠布局，标题用 `clamp()` 加上 `max-width: 14–15ch` 和 `text-wrap: balance`；产品图直接渲染真实组件，渲染不出来就什么都不显示（Bindery 首屏出过两栏布局右侧空白、标题被挤成一词一行的问题）。

---

## 5. 交付前必须核对数字

用 node 脚本把方案里所有金额、合计、百分比、统计数量算一遍（python 在这台机器上不能用）。例：

```bash
node -e "const paid=[1400,2150,2300];const p=paid.reduce((a,b)=>a+b);console.log(p,(p/12000*100).toFixed(1))"
```

需要核对的内容：顶部指标、各列合计、付款前后的变化、折扣和定金、柱状图的最大值、"N 条"和实际行数是否一致、日期推算（比如入职时长）。算出来不对，就把方案、样稿、验收清单一起改掉。

---

## 6. 修复模板（每份方案都要附上）

- **完成度自检**：`Go through the Phase {N} prompt section by section and list every requirement as Done / Partly done / Not done. Do not change code yet.` 然后发：`Now build every item marked Partly done or Not done…`
- **视觉漂移**：重新列一遍 tokens 和禁止项，加一句 "match the attached screenshots"
- **数据对不上**：写清楚期望值和实际值，要求修正种子数据或计算逻辑，并确保 Reset 能恢复
- **实时联动不动 / 动画是假的**：要求改成由服务端事件驱动
- **权限泄露**：要求走集中的权限模块，在服务端过滤
- 再加上这个 case 自己特有的问题（比如翻牌动画、节点重叠、框选坐标不准、误报太多）

---

## 7. 给 用户 的回复格式

- 开头直接说结论：做了什么、选了哪个方向、为什么
- 附上文件链接：样稿 PNG + 方案 md（用 markdown 相对路径链接）
- 用一个小表格列出 Phase 的发送顺序（可以附行号链接）
- 列出 1–3 个"需要注意 / 要先验证的地方"
- 说明自己修正过哪些数字
- 不要大段复述方案内容；英文提示词放在文件里，不要贴进聊天（用户 要求时再贴）
- **文件要让他打得开**：链接从工作区根目录写，`[x.md](Documents/<Case>/x.md)`，不要写 `../Documents/...`（Glasshouse 因此"打不开"）。交付时顺手用 `explorer.exe "<workspace>/<Case>"` 把文件夹打开，并告诉他要拖进 Atoms 的是哪几个文件
- 告诉他发送顺序时说清楚：贴在聊天里的只是其中一段，完整的 N 个 Phase 在文件里；不要让他以为只有聊天里那几条（Glasshouse 被问"这么精细的网站三段提示词就完事了？"）
- Atoms 的工程 Agent 动手前会弹选择题；用户 发截图过来时，逐项解释选项含义并给出该选哪个

---

## 8. 用户 的偏好（已纠正过的）

- 提示词要**事无巨细**：写到交互细节、数值、色号、种子数据
- 模板界面**全英文**；中文要点和验收清单单独写，不粘进 Atoms
- 创意不够好会直接说"很一般"或"丑"。这时换方向、拿出新样稿，不要只做微调
- 先给创意，等他选定后再写完整方案；他说"一个一个来"就只做第一个

---

## 9. 已有案例核对

用户提供案例目录时，先按目标用户、交付物和关键交互比对已有案例，记录新方案相对最接近的案例具体增加了什么。

