---
name: one-click-builder
description: The meta-builder. The user already has WorkBuddy (or any agent with connectors). Give this SKILL.md to WorkBuddy and say "执行" — it guides the user through connector QR-code authorization (Feishu + ima), assembles the three workflow skills (group-chat-digest, ima-inbox, feishu-bitable-tasks), creates the personal Feishu bitable task table from the template, and generates the personal MEMORY.md. One run, ~5 minutes of user time, full personal AI workflow delivered.
agent_created: true
---

# 一键构建：个人 AI 工作流（WorkBuddy 生态版）

> 你（WorkBuddy）拿到这份文档 = 用户委托你为其搭建完整的个人 AI 工作流。
> **核心原则：一切以 WorkBuddy 生态为宿主。模型用你自带的，飞书/ima 走 connector 授权（弹卡扫码），不装任何 CLI/容器/额外运行时。**
> 按阶段顺序执行，每阶段结束向用户报告进度再继续。用户全程只需：说几句话 + 扫 2 次码。

## 阶段总览

```
Phase 1 连接器授权（扫 2 次码） → Phase 2 装配 skill
→ Phase 3 建个人任务表 → Phase 4 生成记忆文件 → Phase 5 验收交付
```

**没有环境检测、没有模型配置、没有 CLI 安装**——用户既然在和你对话，环境就已就绪。

## Phase 1 — 连接器授权（唯一需要用户动手的阶段）

需要两个 connector，均通过 WorkBuddy「+」菜单授权（弹卡 → 用户手机扫码 → 完成）：

1. **飞书 connector**
   - 引导话术：「请点击聊天窗口左下角的『+』菜单，找到『飞书』连接器并连接，用你的飞书账号扫码授权」
   - 授权完成 → 验证：调用飞书接口读取用户信息，成功即过
2. **ima connector**
   - 引导话术：「同样在『+』菜单连接『ima』。注意：连接前请先在手机 ima App 里新建一个名为『待阅读』的知识库（ima 无法通过 API 建库，这 30 秒需要你手动）」
   - 授权完成 → 验证：`get_addable_knowledge_base_list` 能列出「待阅读」库
   - 找不到「待阅读」库 → 提醒用户先建，**不要擅自改存其它库**（skill 铁律）

任一 connector 授权失败/掉线 → **停在该阶段引导重连，不跳过继续**（半装配的工作流比没有更糟）。

## Phase 2 — 装配 3 个 workflow skill

按顺序把以下 SKILL.md 内容写入用户的用户级 skill 目录（`~/.workbuddy/skills/<name>/SKILL.md`）：
1. `skills/ima-inbox/SKILL.md`
2. `skills/feishu-bitable-tasks/SKILL.md`
3. `skills/group-chat-digest/SKILL.md`（依赖前两个，最后装）

每装一个做一次冒烟：
- ima-inbox：`get_addable_knowledge_base_list` 只读验证
- feishu-bitable-tasks：读取 bitable 列表权限（只读）
- group-chat-digest：纯逻辑，无需单独测试

## Phase 3 — 建个人任务表

按 `templates/feishu-bitable/template.md` 规格，通过飞书 connector 的 API：
1. 创建多维表格 → 建数据表（7 字段）→ 建 3 个视图
2. 写入一条测试任务（标题「🔧 构建验收测试任务，可删除」）→ 确认写入成功 → 告知用户可删

若 connector 权限不足以建表（极少见）→ 输出字段配置清单引导用户手动建 5 分钟 → 用户回填 app_token/table_id。

## Phase 4 — 生成记忆文件（工作流的灵魂）

创建/合并用户 `MEMORY.md`（WorkBuddy 用户记忆位置）。内容骨架：

```yaml
# 个人 AI 工作流记忆
owner: <用户名或昵称>
created: <日期>
host: workbuddy

workflow_installed:
  - group-chat-digest   # 群聊总结：转发聊天记录即触发
  - ima-inbox           # 知识库沉淀：转发链接即静默入库
  - feishu-bitable-tasks # 任务表：行动项自动入表

ima_knowledge_bases:
  inbox: { name: 待阅读, id: <Phase 1 解析到> }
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
1. ✅/❌ 两个 connector 状态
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
- 全程不向用户索要任何明文密钥：连接授权走 connector 弹卡，token 由平台管理
