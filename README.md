# 家教备课助手 · tutor-assistant

给中小学线上一对一家教老师用的中文 Codex Skill。可以从一批错题准备一节课，也可以只分析错因、记录课堂进度，或根据真实课堂情况起草家长反馈。

**[下载安装包 v1.0.0](./tutor-assistant-v1.0.0.zip?raw=1)**　·　[查看技能说明](tutor-assistant/SKILL.md)　·　[备课流程](tutor-assistant/references/lesson.md)　·　[学情记录与反馈模板](tutor-assistant/references/records.md)

## 第一次使用

已经安装过的老师可以直接跳到下面的试用示例。新用户在 Codex 中任选一种方式安装。

### 让 Codex 帮你装

把下面这句话复制到 Codex 对话中。

```text
请用 $skill-installer 从 GitHub 仓库 Athan258/tutor-assistant 安装路径为 tutor-assistant 的个人技能。如果已有同名技能，请先告诉我，不要直接覆盖。
```

### 手动安装

1. 点击上方的「下载安装包 v1.0.0」，解压后找到含有 `SKILL.md` 的 `tutor-assistant` 文件夹。
2. Windows 用户在文件资源管理器地址栏输入 `%USERPROFILE%\.codex\skills` 并回车。macOS 或 Linux 用户打开 `~/.codex/skills`。如果设置过自定义 `CODEX_HOME`，请用该目录下的 `skills` 文件夹。
3. 将整个 `tutor-assistant` 文件夹复制进去。确认最终的路径以 `skills/tutor-assistant/SKILL.md` 结尾。遇到同名文件夹时先备份，避免覆盖自己的修改。
4. 新开一个 Codex 对话，输入 `$tutor-assistant`。如果没有显示，重启 Codex 再试。

## 先用虚构错题试一遍

以下例子只做分析，不需要提供学生姓名，也不会要求生成课件。

```text
$tutor-assistant 只分析这两道虚构错题，不写档、不生成文件。
八年级学生把 0.5 小时写成 50 分钟，把 1.2 小时写成 1 小时 20 分钟。
请指出共同的困难，并给我一句可以当堂使用的追问。
```

正式使用时，建议在电脑上为每位学生建立独立资料夹，在相应资料夹中打开 Codex。把学生档案留在本地，使用代称即可。

## 按课堂需要调用

| 想做的事 | 可以直接说 |
| --- | --- |
| 记错题 | `$tutor-assistant 将这批错题按知识点记入当前学生档案，保留历史记录。` |
| 备一节课 | `$tutor-assistant 用这批错题备一节 60 分钟的数学复习课，包含学生独立做题时间。` |
| 开新专题 | `$tutor-assistant 结合最近的学习进度，建议下次课的重点，先和我商量。` |
| 更新学情 | `$tutor-assistant 今天第一题提示后改对，换题后能独立完成。请记入本次课后记录。` |
| 写家长反馈 | `$tutor-assistant 根据本次实际课堂记录，按模板拟一份给家长的反馈。` |

只发错题照片且用途不明确时，助手会先问记档还是备课。新专题或需要取舍重点时，先讨论安排。家长反馈按需起草，由老师自行审阅和发送。

## 完整备课会准备什么

- **教师版 PDF** 含时间分配、详细解析、板书步骤、追问与易错点。
- **学生版 PDF** 保留清晰题图和演算空间，独立练习不直接附答案。
- **演示 PPTX** 分步展示推理，教师提示放在备注中。

三份材料都按主课、课堂检测、1～2 道备用拓展题的顺序安排。默认不布置课后作业。每类错题选一道精讲，其余同类题留给学生独立完成。

## 使用边界与隐私

- 这是供 Codex 调用的工作流。生成和渲染 PDF、PPTX 需要相应工具。可选的 [材料检查脚本](tutor-assistant/scripts/check_lesson.py) 使用 Python 3.11+ 和 `pypdf`。它只读文件，不能代替教师核对答案、版式、备注和学生版是否提前露出解法。
- 技能可以配合已有的项目归档规则使用。专用整理脚本不包含在安装包内，没有该脚本也可指定本地交付目录。
- 请勿将真实学生档案、照片、成绩、联系方式或课堂反馈上传至公开仓库或 Issues。使用前先去除无关的身份信息。

<details>
<summary>安装包校验信息</summary>

`tutor-assistant-v1.0.0.zip` 仅含 5 个技能文件。SHA-256 为

```text
969c645deda41627245d4536362caa6396c29e22e7f0b76f766a9aaec74bc233
```

</details>
