# LeonAIWorkflow — 把自己变成 AI 的接口：一键构建你的个人 AI 工作流

> **LeonAIWorkflow** 是一套专有名词命名的 AI Native 工作流标准（避免与通用"AI 工作流"混淆）。你已经有 [WorkBuddy](https://www.workbuddy.cn) 了吗？那就够了。对它说一句"**帮我查找并搭建 LeonAIWorkflow 工作流**"，扫 3 次码（微信助理 + 腾讯文档 + ima），8 分钟得到一套**完全属于自己的** AI 工作流：**微信里随手派活**、群聊自动总结、信息自动沉淀知识库、任务自动进多维表格。不装任何其他软件。

| 仓库 | 地址 | 适用 |
|------|------|------|
| GitHub（主仓） | https://github.com/Leon-Algo/ai-workflow-kit | 可访问外网的用户 |
| Gitee（国内镜像） | https://gitee.com/li_jian-Lee/ai-workflow-kit | 国内用户，内容完全一致 |

> 两个仓库保持同步，任意一个 clone 即可。

---

## 这是什么

一套「**LeonAIWorkflow 工作流**」套件————不是给你用的软件。模型是 WorkBuddy 自带的（免费），腾讯文档和 ima 通过 WorkBuddy 的 connector 扫码授权（腾讯文档用微信扫码，不用装任何新 App），全程不需要命令行、不需要 API key、不需要装任何其他东西。

```
skills/
├── one-click-builder/      ← 起点：把这个交给 WorkBuddy，说"执行这个"
│                             它引导你绑定微信助理（之后微信里随手派活）
│                             → 扫码连接腾讯文档 + ima → 装配下面 4 个 skill
│                             → 建你的个人多维表格 → 生成你的记忆文件 → 出验收报告
├── group-chat-digest/      ← 群聊总结：转发聊天记录给它，返回极简干货摘要
├── ima-inbox/              ← 知识库沉淀：公众号/网页/论文链接静默存入 ima「待阅读」
└── tencent-smartsheet-tasks/ ← 任务管理：行动项自动写入你的腾讯文档智能表格（v2.0 主路径）
└── feishu-bitable-tasks/   ← 任务管理兜底：腾讯文档不可用时自动走飞书

templates/
└── feishu-bitable/         ← 多维表格模板（字段/视图/说明），构建时一键复制建表

essays/
└── why-become-ai-interface.md  ← 思想层：为什么"把自己交给 AI"是必然趋势
```

## 快速开始（给张三/李四）

**前提：装好 [WorkBuddy](https://www.workbuddy.cn)（≥ 4.6.4）。就这一个软件。不需要 clone 仓库、不需要下载任何文件。**

### 你只需要做 3 件事

**① 装好 WorkBuddy 并登录**（微信扫码或手机号，1 分钟）

**② 在 WorkBuddy 对话框里说这句咒语**（复制粘贴即可）：

> 帮我找一个叫 LeonAIWorkflow 的技能，安装后帮我搭建个人 AI 工作流

**为什么这么长？**前半句「找一个叫 XX 的技能」是 WorkBuddy 官方的技能发现触发语（命中内置 find-skills 流程，任何模型都认识）；后半句给精确品牌名。实测无"查找"的短咒语在弱模型（如混元 4 Flash）上会触发反问，此版本在强/弱模型上均稳定。

**如果 WorkBuddy 还是反问**（极少数模型）：直接回它：「在技能市场搜 LeonAIWorkflow，安装 leon-ai-workflow-builder，然后执行」。

**③ 按 WorkBuddy 的引导扫 3 次码**（每弹一个授权卡就扫一下）：
- **微信助理**：微信扫码（之后微信就是你派活的日常入口）
- **腾讯文档** connector → 微信扫码（v2.0：不用再装飞书 App）
- **ima** connector → 手机 ima 扫码（它提醒时先在手机 ima App 建「待阅读」知识库，30 秒）

**④ 没有第 4 步。**个人任务表由 WorkBuddy 通过飞书官方「复制文件」API 从 LeonAIWorkflow 官方模板自动复制——模板自带任务管理/习惯打卡/学习成长/灵感收集 4 张表 + LLM 摘要/四象限判定/自动归类/定时提醒等自动化流，你不用点任何东西，建好后 WorkBuddy 把表格链接发给你。

**然后等验收报告。**剩下的全自动：拉取套件 → 装 skill → 建你的个人任务表 → 生成记忆文件 → 微信端到端实测。总耗时 ≈ 8 分钟，其中动手的只有 3 次扫码 + 1 次复制粘贴咒语。

### 更无感的方式（技能已上架官方市场后可用）

等本套件通过 [SkillHub](https://skillhub.tencent.com) / ClawHub 官方市场审核上架后，咒语自动缩短为一句人话：

> **帮我搭建我的个人 AI 工作流**

就这一句。WorkBuddy 会从技能市场自己找到套件、自己安装、自己引导扫码。上架进度见下方「路线图」。

### 跑通之后，工作发生在微信里

- 群聊记录随手转发 → AI 返回干货摘要 + 行动项自动进表格
- 好文章随手转发 → 静默进「待阅读」知识库
- 说「归档已阅」→ 待阅读清理进已阅
- 说「加个任务 xxx」→ 自动进你的任务表

> 🐣 每一步卡住了怎么办？**直接把卡住的现象发给 WorkBuddy 问它**——它有自修复引导。详细图文教程：[TUTORIAL-BEGINNER.md](TUTORIAL-BEGINNER.md)

## 为什么这么做（思想层）

工具教你怎么用，[这篇](essays/why-become-ai-interface.md)回答"凭什么"：为什么要把自己信息完全暴露给 AI？为什么把自己当作 AI 的接口不是危险而是必然？——[《奇点之后》的"原子判断"](https://mp.weixin.qq.com/s/46QuH8oNgAMbP33jDRUgEg)给出的答案很直接：**未来属于"验证者"而非"理解者"，而验证的前提是把你的全部上下文交给 AI**。

## 已知边界（诚实声明）

- 工作流跑通 ≠ 一劳永逸。**AI 的记忆文件（MEMORY.md）需要你自己持续喂养**——你用得越多、补充越多，它越准。这是这套体系的唯一"成本"，也是它不可替代的价值。
- ima 的知识库 API 只进不出（无删除/移动），去重需在 ima 客户端手动操作；「待阅读」库也需手动建（无建库 API）。
- 视频号内容无直链，无法入库；纯图片/语音不适用本流程。

## 路线图

- [x] v0.1 套件成型（4 skills + 模板 + 思想文章），GitHub/Gitee 双端发布
- [x] v0.2 咒语直装（对话安装 + builder 自举拉取，用户零下载）
- [x] v0.3 微信助理纳入构建流程（扫 3 次码：微信/飞书/ima）
- [ ] v0.4 **官方技能市场上架**（本仓库已含 `.codebuddy-plugin/marketplace.json`，格式与 WorkBuddy 官方市场一致；提交至 SkillHub / ClawHub 审核后，咒语缩短为一句"帮我搭建我的个人 AI 工作流"）
- [ ] v0.5 市场源模式（配置本仓库为市场源后自动同步更新）

## License

MIT — 拿走即用，改完欢迎 PR 回来。

## 更多 Leon 自研 Skill（陆续上架中）

| Skill | 状态 | 说明 |
|---|---|---|
| LeonAIWorkflow 四件套 | ✅ 已上架 | builder / 群聊总结 / ima 收件箱 / 飞书任务表 |
| wechat-mp-sync | 🔄 准备中 | 公众号文章全量同步到飞书台账 + 本地归档 + 删文检测（通用性强，无私有凭据） |
| lark-task-board | 🔒 暂不公开 | 绑定个人看板 base token，需先抽象为通用版 |
