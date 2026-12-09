# AI Workflow Kit — 把自己变成 AI 的接口：一键构建你的个人 AI 工作流

> 张三、李四拿到这个仓库，用自己的 AI（WorkBuddy / Codex / Claude Code 等任何 agent）跑一遍「一键构建 skill」，20 分钟得到一套**完全属于自己的** AI 工作流：群聊自动总结、信息自动沉淀知识库、任务自动进多维表格。

| 仓库 | 地址 | 适用 |
|------|------|------|
| GitHub（主仓） | https://github.com/Leon-Algo/ai-workflow-kit | 可访问外网的用户 |
| Gitee（国内镜像） | https://gitee.com/li_jian-Lee/ai-workflow-kit | 国内用户，内容完全一致 |

> 两个仓库保持同步，任意一个 clone 即可。Gitee 为主推入口时后续更新同样双端推送。

---

## 这是什么

一套「**给 AI 用的工作流套件**」——不是给你用的软件。你不需要学任何工具，你只需要把下面 4 个东西交给你的 AI，让它照着执行：

```
skills/
├── one-click-builder/      ← 起点：把这个交给你的 AI，说"执行这个"
│                             它会检测/安装 WorkBuddy → 装配下面 3 个 skill
│                             → 建你的个人多维表格 → 生成你的记忆文件
├── group-chat-digest/      ← 群聊总结：转发聊天记录给它，返回极简干货摘要
├── ima-inbox/              ← 知识库沉淀：公众号/网页/论文链接静默存入 ima「待阅读」
└── feishu-bitable-tasks/   ← 任务管理：行动项自动写入你的飞书多维表格

templates/
└── feishu-bitable/         ← 多维表格模板（字段/视图/说明），构建时一键复制建表

essays/
└── why-become-ai-interface.md  ← 思想层：为什么"把自己交给 AI"是必然趋势
```

## 快速开始（给张三/李四）

1. 确认你有一个能执行 skill 的 AI（推荐 [WorkBuddy](https://www.workbuddy.cn)，免费模型即可跑通全部流程）
2. 把 `skills/one-click-builder/SKILL.md` 的内容发给你的 AI，说：**「按这个文档执行，帮我构建我的个人 AI 工作流」**
3. AI 会引导你完成：登录飞书/ima → 自动建表 → 装配 skill → 生成你的 `MEMORY.md` 记忆文件
4. 结束后你会得到一份验收报告。之后的工作流就是：
   - 群聊记录随手转发 → AI 返回干货摘要 + 行动项自动进表格
   - 好文章随手转发 → 静默进「待阅读」知识库
   - 说「归档已阅」→ 待阅读清理进已阅

## 为什么这么做（思想层）

工具教你怎么用，[这篇](essays/why-become-ai-interface.md)回答"凭什么"：为什么要把自己信息完全暴露给 AI？为什么把自己当作 AI 的接口不是危险而是必然？——[《奇点之后》的"原子判断"](https://mp.weixin.qq.com/s/46QuH8oNgAMbP33jDRUgEg)给出的答案很直接：**未来属于"验证者"而非"理解者"，而验证的前提是把你的全部上下文交给 AI**。

## 已知边界（诚实声明）

- 工作流跑通 ≠ 一劳永逸。**AI 的记忆文件（MEMORY.md）需要你自己持续喂养**——你用得越多、补充越多，它越准。这是这套体系的唯一"成本"，也是它不可替代的价值。
- ima 的知识库 API 只进不出（无删除/移动），去重需在 ima 客户端手动操作。
- 视频号内容无直链，无法入库；纯图片/语音不适用本流程。

## License

MIT — 拿走即用，改完欢迎 PR 回来。
