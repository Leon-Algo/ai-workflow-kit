---
name: one-click-builder
description: The meta-builder. Give this SKILL.md to your AI agent (WorkBuddy / Codex / Claude Code) and say "execute it" — the agent will detect or install WorkBuddy, configure a free model, assemble the three workflow skills (group-chat-digest, ima-inbox, feishu-bitable-tasks), create the user's personal Feishu bitable task table from the template, and generate the personal MEMORY.md. One run, ~20 minutes, full personal AI workflow delivered.
agent_created: true
---

# 一键构建：个人 AI 工作流（meta-builder）

> 你（AI agent）拿到这份文档 = 用户委托你为其搭建完整的个人 AI 工作流。按阶段顺序执行，每个阶段结束向用户报告进度再继续。全程 ~20 分钟。

## 阶段总览

```
Phase 0 环境检测 → Phase 1 模型配置 → Phase 2 装配 skill
→ Phase 3 建个人任务表 → Phase 4 生成记忆文件 → Phase 5 验收交付
```

## Phase 0 — 环境检测与安装

1. 检测本机是否已有 WorkBuddy：
   - Windows：查 `%LOCALAPPDATA%\Programs\WorkBuddy\` 或运行中的 `WorkBuddy` 进程
   - macOS：查 `/Applications/WorkBuddy.app`
2. **已装** → 直接进入 Phase 1。
3. **未装** → 告诉用户：
   - 下载地址 `https://www.workbuddy.cn`，安装后从左侧「专家」无需配置即可用免费模型
   - 用户确认装好后，回到本阶段重新检测
4. 备选路径（不用 WorkBuddy 的用户）：Codex / Claude Code 等任何能装 skill 的 agent 均可——把本仓库 `skills/` 下三个目录复制到其 skill 目录（WorkBuddy: `~/.workbuddy/skills/`；Claude Code: `~/.claude/skills/`），Phase 1 跳过，直接 Phase 3。

## Phase 1 — 模型与连接配置

引导用户在 WorkBuddy 内完成（一次性）：
1. 模型：默认免费模型即可跑通全部流程，无需配置付费 key
2. 从「+」菜单连接两个 connector：
   - **飞书**：授权后 AI 可建表/写任务
   - **ima**：授权后 AI 可存知识库
3. 验证连接：AI 调一次飞书 `get_me` 类接口 + ima `get_addable_knowledge_base_list`，任一失败则引导重连

## Phase 2 — 装配 3 个 workflow skill

按顺序把以下 SKILL.md 内容写入用户的用户级 skill 目录（`~/.workbuddy/skills/<name>/SKILL.md`）：
1. `skills/ima-inbox/SKILL.md`
2. `skills/feishu-bitable-tasks/SKILL.md`
3. `skills/group-chat-digest/SKILL.md`（依赖前两个，最后装）

每装一个：立即做一次**冒烟测试**：
- ima-inbox：解析一个知识库列表（只读，无副作用）
- feishu-bitable-tasks：读取 bitable 列表权限（只读）
- group-chat-digest：无需单独测试（纯逻辑，运行时依赖前两个）

## Phase 3 — 创建个人任务表

按 `templates/feishu-bitable/template.md` 规格：
1. 有 API 权限 → 全自动建表（应用 → 数据表 → 7 字段 → 3 视图）
2. 只有客户端 → 输出字段配置清单，引导用户手动建 5 分钟，回填 `app_token`/`table_id`
3. 建完发一条测试任务进表（标题「🔧 构建验收测试任务」，描述注明可删），确认写入成功后让用户删掉

## Phase 4 — 生成记忆文件（这套工作流的灵魂）

创建/合并用户的 `MEMORY.md`（路径：WorkBuddy 用户记忆目录，agent 各有约定位置）。内容骨架：

```yaml
# 个人 AI 工作流记忆
owner: <用户名或昵称>
created: <日期>

workflow_installed:
  - group-chat-digest   # 群聊总结：转发聊天记录即触发
  - ima-inbox           # 知识库沉淀：转发链接即静默入库
  - feishu-bitable-tasks # 任务表：行动项自动入表

ima_knowledge_bases:
  inbox: { name: 待阅读, id: <Phase 2 解析到> }
  archive: { name: 已阅, id: <解析到则填，没有则注明"未建"> }

feishu_bitable:
  app_token: <Phase 3 获得>
  table_id: <Phase 3 获得>
  table_name: AI 任务表
  rule: 只填标题和描述；状态默认待办；优先级/截止日仅上下文明确时填

habits:
  - 转发干净链接=存库，静默收件，批量后只报计数
  - 转发群聊记录=总结+行动项入表+顺手入库
  - AI 创建任务只填标题和描述
```

**写完后告诉用户**：这份文件是 AI 的长期记忆，用得越多、往里补得越多（项目背景/偏好/常用链接/惯用词），AI 就越准。这是整个体系唯一需要人工持续投入的地方。

## Phase 5 — 验收交付

跑一遍端到端冒烟，输出验收报告（HTML 或 Markdown）：
1. ✅/❌ 环境与模型
2. ✅/❌ 三个 skill 装配 + 冒烟结果
3. ✅/❌ 任务表创建 + 测试任务写入
4. ✅/❌ 记忆文件生成
5. 交付「使用速查」卡片给用户：
   - 转发群聊记录 → 自动总结+建任务
   - 转发文章链接 → 静默入待阅读
   - 说「归档已阅」→ 清理收件箱
   - 说「加个任务 xx」→ 直接进表

## 失败处理

- 任一 connector 连不上 → 停在该阶段引导重连，**不要跳过继续**（半装配的工作流比没有更糟——用户会以为好了，用的时候才发现缺件）
- 用户没有飞书/ima 账号 → Phase 1 引导注册（均免费）；实在不想用 ima → 该 skill 标记禁用，其余照常
- 全程不向用户索要任何明文密钥：连接授权走平台 OAuth，token 由 connector 管理
