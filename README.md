# academic-aigc-reducer

中文学术论文结构重构与降 AIGC 率 Antigravity Skill：通过 17 条句式与论述重构规则、7 步修改流程、18 项交付前强制自查清单及 Python 表层特征扫描脚本，系统性消除机械 AI 表达并严格守住学术准确性。

## 核心特性

- **结构重构而非同义词替换**：聚焦拆解长定语堆叠、调整密集“动宾+了”骨架、消除落单短句与雷同句式、补全中间过程与因果链条。
- **文献综述专项规范**：避免学者姓名+结论流水账，按研究尺度/对象/方法/结论组织衔接，严禁编造未核验的文献继承或反驳关系。
- **8 类章节差异化策略**：针对研究背景、概念界定、文献综述、理论基础、作用机制、现状分析、优化路径、结论与展望采用不同的扩充深度。
- **18 项交付前强制自查 + 辅助扫描脚本**：提供可本地运行的 `audit_text.py` 快速定位显性禁用词、套路衔接与可疑句长。
- **学术红线守恒**：严格保留术语、数据、样本量、研究时段、统计显著性、引文编号与研究边界。

## 目录结构

```text
academic-aigc-reducer/
├── SKILL.md                    # 主技能指令（规则速查、7步流程、18项自查清单）
├── README.md                   # 说明文档与安装使用指南
├── LICENSE                     # MIT License
├── .gitignore
├── references/
│   ├── rules-detailed.md       # 17 条规则完整详释、跨学科正反例与边界说明
│   └── user-cases.md           # 持续学习与用户修改样本归档模板
└── scripts/
    └── audit_text.py           # 表层特征辅助扫描脚本（Python 3 标准库）
```

## 安装方法

将本仓库克隆至本地全局技能目录：

```bash
git clone https://github.com/xu-sport-lab/academic-aigc-reducer.git ~/.agents/skills/academic-aigc-reducer
```

（Windows PowerShell 路径通常为 `C:\Users\<用户名>\.agents\skills\academic-aigc-reducer`。）

## 使用方式

1. **在 Antigravity 中触发**：直接发送论文片段或 `.docx` 文件路径，说明需要“降 AIGC 率 / 去 AI 味 / 结构性改写 / 文献综述重构”及需保留的内容边界即可自动激活。
2. **表层特征辅助扫描**（可选）：

```bash
python scripts/audit_text.py --file path/to/paper.txt
```

或通过管道传入 UTF-8 文本，快速定位显性禁用词、套路衔接词、高频骨架与可疑句长（脚本仅作辅助，不可替代语义重构与 18 项强制自查）。

## 学术规范声明

本工具仅用于辅助改善学术论文的语言结构与可读性，使用过程中须严格遵守学术诚信规范，不得编造数据、事实或未核验的文献关系。

## License

[MIT](./LICENSE)
