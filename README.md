<div align="center">

<img src="./assets/banner.svg" alt="academic-aigc-reducer banner" width="100%" />

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Antigravity-Skill-6366f1.svg?style=flat-square" alt="Antigravity Skill" />
  <img src="https://img.shields.io/badge/Python-3.8%2B%20(Zero%20Deps)-10b981.svg?style=flat-square" alt="Python 3.8+" />
  <img src="https://img.shields.io/badge/Rules-17%20Core%20Rules-0ea5e9.svg?style=flat-square" alt="17 Core Rules" />
  <img src="https://img.shields.io/badge/Checklist-18%20Items-8b5cf6.svg?style=flat-square" alt="18 Checklist Items" />
</p>

<p>
  <a href="#-为什么不是简单降重">✨ 核心特点</a> ·
  <a href="#-改写效果对比">🔍 改写对比</a> ·
  <a href="#-7-步执行闭环">🧭 执行流程</a> ·
  <a href="#-规则体系总览">📐 规则体系</a> ·
  <a href="#-快速安装">📦 快速安装</a> ·
  <a href="#-使用方式">🚀 使用方式</a> ·
  <a href="#-表层特征辅助扫描脚本">🛠️ 辅助脚本</a>
</p>

</div>

---

## ✨ 为什么不是简单降重？

常见的“同义词替换 + 语序微调”往往只改表面词藻，不仅保留了典型的 AI 句式骨架（长定语堆叠、高频“动宾+了”、流水账式文献罗列），还容易把学术术语和限定条件改坏。

**`academic-aigc-reducer`** 将中文学术论文改写拆解为**信息重组 → 句式破壁 → 因果补全 → 逐项自查**四层结构化工程：

- **结构重构**：拆解长定语名词串，打散高频重复骨架，消除落单短句与无效凑字。
- **逻辑补全**：补足“措施 → 中间环节 → 结果”的中间过程，按章节功能差异化控制扩充深度。
- **文献综述专项**：拒绝“张某某发现……李某某表明……”的清单流水账，按尺度、对象、方法或结论真实衔接。
- **学术红线守恒**：严格保留术语、数据、样本量、研究时段、统计显著性、引文编号与研究边界，绝不将相关改因果或编造未核验结论。

---

## 🔍 改写效果对比

| 典型 AI 病灶 | 原文（机械堆叠 / 流水账） | 重构后（结构清晰 / 自然严谨） |
| :--- | :--- | :--- |
| **长定语名词串**<br>（规则 1） | 数字转型背景下高校教师数字素养提升的制约因素与优化路径。 | 随着高校教学逐步向数字化转型，教师的数字素养在提升过程中仍面临不少制约，需要结合这些现实障碍来寻找可行的改进方式。 |
| **文献综述流水账**<br>（规则 13） | 李某某等（2023）研究发现研发补贴促进新能源升级[12]。陈某某等（2025）研究发现专利质量与融资约束起到中介作用[19]。 | 李某某等（2023）基于全国 30 个省份的面板数据进行检验，发现研发补贴对新能源产业升级具有显著的正向影响[12]。与宏观省域层面的考察有所不同，陈某某等（2025）将视角下沉至微观制造企业，转而从专利质量与融资约束切入展开机制分析[19]。 |

> 更多跨学科正反例（经管、公共管理、教育、工科实证）请查看 [references/rules-detailed.md](./references/rules-detailed.md)。

---

## 🧭 7 步执行闭环

```mermaid
flowchart LR
    A["1. 理解原文<br/>锁定术语与边界"] --> B["2. 识别问题<br/>结构诊断 + 脚本扫描"]
    B --> C["3. 重组信息<br/>拆 / 合 / 换序"]
    C --> D["4. 有效扩充<br/>按章节补足依据与过程"]
    D --> E["5. 调整段落<br/>分主题展开与自然衔接"]
    E --> F["6. 逐字复查<br/>18 项清单 + 脚本复核"]
    F --> G["7. 核对交付<br/>原文比对与边界说明"]
```

---

## 📐 规则体系总览

| 模块 | 覆盖规则 | 核心改造目标 | 详释文档 |
| :--- | :--- | :--- | :--- |
| **一、句式结构修改** | 规则 1–4 | 拆解长定语串、调整“动宾+了”密度、消灭落单句、打破雷同骨架 | [查看详释](./references/rules-detailed.md#一句式结构的修改规则-14) |
| **二、内容组织与论述** | 规则 5–10 | 去空泛概括、补足依据与用途、重构罗列、分主题展开、写清因果链 | [查看详释](./references/rules-detailed.md#二内容组织与论述规则-510) |
| **三、文献综述专项** | 规则 11–15 | 拆句不重复、不凑无效分句、破除姓名流水账、8 类章节差异化扩充 | [查看详释](./references/rules-detailed.md#三文献综述专项方法规则-1115) |
| **四、表达习惯与边界** | 规则 16–17 | 禁用词与套路衔接控制、控制高频词与标点密度、守住学术严谨边界 | [查看详释](./references/rules-detailed.md#四全文表达习惯与学术边界规则-1617) |

<details>
<summary><b>📋 展开查看：18 项交付前强制自查清单</b></summary>

1. 是否逐字逐句修改了所有指定内容，没有跳过或遗漏需修改的段落？
2. 是否拆解了连续嵌套的长定语名词组合？
3. 是否控制了重复出现的动宾句式？
4. 是否因为修改而产生了新的固定句式？
5. 是否仍然存在落单句子？
6. 是否出现过长、信息过度集中的句子？
7. 每个完整句子是否原则上具有两三个相互关联的短分句？
8. 是否为了凑分句而增加无效信息？
9. 是否存在拆分之后反复表达同一信息的句子？
10. 是否存在顿号及“和”“与”的密集连接？
11. 是否出现明确禁止的词语及句式？
12. 是否将机械化概括转化为具体论述？
13. 是否补充了必要的依据、用途或内容价值？
14. 是否写清楚必要的中间过程及因果关系？
15. 不同主题是否得到了充分而有区别的论述？
16. 内容扩充是否具有实际意义，没有单纯增加字数？
17. 是否保持了学术术语、数据、文献来源及研究结论的准确性？
18. 是否完整保留了用户明确要求不修改的内容？

</details>

---

## 📦 快速安装

将本仓库克隆至本地 Antigravity 全局技能目录即可自动生效：

**macOS / Linux：**
```bash
git clone https://github.com/xu-sport-lab/academic-aigc-reducer.git ~/.agents/skills/academic-aigc-reducer
```

**Windows PowerShell：**
```powershell
git clone https://github.com/xu-sport-lab/academic-aigc-reducer.git "$env:USERPROFILE\.agents\skills\academic-aigc-reducer"
```

---

## 🚀 使用方式

安装完成后，在新会话中无需重复粘贴规则，直接按以下方式调用：

- **段落改写（推荐指明章节功能）**：
  > 用 `academic-aigc-reducer` 降低下面这段【文献综述 / 作用机制 / 现状分析 / 优化路径】的 AIGC 率，保留所有专业术语、数据和引文编号。
- **Word `.docx` 整章改写**：
  > 用 `academic-aigc-reducer` 修改 `D:\xxx\论文.docx` 的第三章，其他章节原样保留，改完导出新的 `.docx` 并附自查说明。
- **沉淀个人学术表达偏好**：
  > 把刚才那段我定稿后的修改记录到 `academic-aigc-reducer` 的 [user-cases.md](./references/user-cases.md)。

---

## 🛠️ 表层特征辅助扫描脚本

项目内置零外部依赖的 Python 3 扫描脚本 [scripts/audit_text.py](./scripts/audit_text.py)，可在修改前后快速定位显性表层问题：

```bash
python scripts/audit_text.py --file path/to/paper.txt
```

<details>
<summary><b>💻 点击查看终端扫描输出示例</b></summary>

```text
============================================================
【学术论文表层特征辅助扫描报告】
说明：本报告仅用于快速定位显性表层问题，不可替代语义重构与 18 项强制自查。
============================================================
文本统计：约 89 字符，3 个切分句。

【1. 明确禁用表达与套路衔接（规则 16）】
  - [命中 1 次] 禁用词「赋能」：赋能
  - [命中 1 次] 套路衔接「首先/其次/再次」：首先

【2. 代词频率提示（规则 14、16：少用“其/它/该”，确保指代明确）】
  - 「其」1 次，「它」0 次，「该」0 次

【3. 高频骨架与“动宾+了”密度（规则 2、4、16）】
  - [1 次] 常见动宾+了：研究了
  - [2 次] 高频情态/功能词：需要 | 需要

【4. 逐句结构预警（规则 1、3、16）】
  - 句#2 [疑为落单短句(无分句)]：不同内容需要讲清楚不同信息。
  - 句#3 [名词连接密集(顿号2/和与1)]：项目需要完善管理制度、运营机制、评价体系和监督反馈。
```

</details>

---

## 📁 目录结构

```text
academic-aigc-reducer/
├── SKILL.md                    # 主技能指令（规则速查、7步流程、18项自查清单）
├── README.md                   # 项目说明与使用指南
├── LICENSE                     # MIT License
├── .gitignore
├── assets/
│   └── banner.svg              # 仓库视觉 Banner
├── references/
│   ├── rules-detailed.md       # 17 条规则完整详释、跨学科正反例与边界说明
│   └── user-cases.md           # 持续学习与用户修改样本归档模板
└── scripts/
    └── audit_text.py           # 表层特征辅助扫描脚本（Python 3 标准库）
```

> [!NOTE]
> **学术规范声明**：本工具仅用于辅助改善学术论文的语言结构与可读性，使用过程中须严格遵守学术诚信规范，不得编造数据、事实或未核验的文献关系。

---

<div align="center">
  <sub>Released under the <a href="./LICENSE">MIT License</a> · Built for Antigravity</sub>
</div>
