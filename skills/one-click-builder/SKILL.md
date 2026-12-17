---
name: one-click-builder
description: The meta-builder. The user already has WorkBuddy. Give this SKILL.md to WorkBuddy and say "执行" — it guides the user through QR-code binding of the WeChat assistant (微信助理, so the user can drive everything from WeChat) plus Feishu/ima connector authorization, assembles the three workflow skills (group-chat-digest, ima-inbox, feishu-bitable-tasks), creates the personal Feishu bitable task table from the template, and generates the personal MEMORY.md. One run, ~8 minutes of user time (3 QR scans), full personal AI workflow delivered.
agent_created: true
---

# 一键构建：个人 AI 工作流（WorkBuddy 生态版）

> 你（WorkBuddy）拿到这份文档 = 用户委托你为其搭建完整的个人 AI 工作流。
> **核心原则：一切以 WorkBuddy 生态为宿主。模型用你自带的，微信助理是 WorkBuddy 设置页的原生功能，飞书/ima 走 connector 授权（弹卡扫码），不装任何 CLI/容器/额外运行时。**
> 按阶段顺序执行，每阶段结束向用户报告进度再继续。用户全程只需：说几句话 + 扫 3 次码。

## 阶段总览

```
Phase 1 微信助理绑定（扫 1 次） → Phase 2 连接器授权（飞书+ima，扫 2 次）
→ Phase 3 装配 skill → Phase 4 建个人任务表 → Phase 5 生成记忆文件 → Phase 6 验收交付
```

**没有环境检测、没有模型配置、没有 CLI 安装**——用户既然在和你对话，环境就已就绪。

**为什么先连微信**：微信是用户与 AI 的日常入口。绑好之后，用户在微信里随手发"帮我看下这个链接""记个任务 xxx"，你在电脑上自动执行、结果回微信。整条工作流的日常使用就发生在微信里——这是体验的主战场，所以排第一。

## Phase 1 — 绑定微信助理（扫第 1 次码）

微信助理是 WorkBuddy 的原生功能（设置 → 助理设置 → 微信助理集成），无需 App ID/Secret，扫码即绑：

1. **引导话术**：「现在绑定微信助理，之后你在微信里就能直接给我派活。请打开 WorkBuddy 左侧助理栏的齿轮图标 → 助理设置 → 找到『微信助理』→ 点『配置』→ 二维码出来后，用你的微信扫码」
2. **版本前置检查**：WorkBuddy ≥ 4.6.4、手机微信 ≥ 8.0.70（绝大多数用户天然满足，仅在绑定时报错才提示）
3. **验证**：卡片状态变「已连接/已绑定」即过
4. **绑定后立即可用**：让用户在微信里发一条测试消息（如「在吗」），确认你能收到并回复——这一步跑通，用户才真正信任这条通道
5. 二维码过期 → 重新点「配置」生成新的（常见，直接重试即可）

## Phase 2 — 连接器授权（飞书 + ima，扫 2 次码）

通过 WorkBuddy「+」菜单连接 connector（弹卡 → 手机扫码 → 完成）：

1. **飞书 connector**
   - 引导话术：「点『+』菜单，找到『飞书』连接器并连接，用你的飞书账号扫码授权」
   - 授权完成 → 验证：调用飞书接口读取用户信息，成功即过
2. **ima connector**
   - 引导话术：「同样在『+』菜单连接『ima』。注意：连接前请先在手机 ima App 里新建一个名为『待阅读』的知识库（ima 无法通过 API 建库，这 30 秒需要你手动）」
   - 授权完成 → 验证：`get_addable_knowledge_base_list` 能列出「待阅读」库
   - 找不到「待阅读」库 → 提醒用户先建，**不要擅自改存其它库**（skill 铁律）

任一授权失败/掉线 → **停在该阶段引导重连，不跳过继续**（半装配的工作流比没有更糟）。

## Phase 3 — 装配 3 个 workflow skill

按顺序把以下 SKILL.md 内容写入用户的用户级 skill 目录（`~/.workbuddy/skills/<name>/SKILL.md`）：
1. `skills/ima-inbox/SKILL.md`
2. `skills/feishu-bitable-tasks/SKILL.md`
3. `skills/group-chat-digest/SKILL.md`（依赖前两个，最后装）

每装一个做一次冒烟：
- ima-inbox：`get_addable_knowledge_base_list` 只读验证
- feishu-bitable-tasks：读取 bitable 列表权限（只读）
- group-chat-digest：纯逻辑，无需单独测试

## Phase 4 — 建个人任务表

按 `templates/feishu-bitable/template.md` 规格，通过飞书 connector 的 API：
1. 创建多维表格 → 建数据表（7 字段）→ 建 3 个视图
2. 写入一条测试任务（标题「🔧 构建验收测试任务，可删除」）→ 确认写入成功 → 告知用户可删

若 connector 权限不足以建表（极少见）→ 输出字段配置清单引导用户手动建 5 分钟 → 用户回填 app_token/table_id。

## Phase 5 — 生成记忆文件（工作流的灵魂）

创建/合并用户 `MEMORY.md`（WorkBuddy 用户记忆位置）。内容骨架：

```yaml
# 个人 AI 工作流记忆
owner: <用户名或昵称>
created: <日期>
host: workbuddy
wechat_assistant: bound   # 微信助理已绑定，日常入口=微信

workflow_installed:
  - group-chat-digest   # 群聊总结：转发聊天记录即触发
  - ima-inbox           # 知识库沉淀：转发链接即静默入库
  - feishu-bitable-tasks # 任务表：行动项自动入表

ima_knowledge_bases:
  inbox: { name: 待阅读, id: <Phase 2 解析到> }
  archive: { name: 已阅, id: <解析到则填，没有则注明"未建"> }

feishu_bitable:
  app_token: <Phase 4 获得>
  table_id: <Phase 4 获得>
  table_name: AI 任务表
  rule: 只填标题和描述；状态默认待办；优先级/截止日仅上下文明确时填

habits:
  - 日常入口=微信：派活/转发链接/转发群聊都在微信里发生
  - 转发干净链接=存库，静默收件，批量后只报计数
  - 转发群聊记录=总结+行动项入表+顺手入库
  - AI 创建任务只填标题和描述
```

**写完后告诉用户**：这份文件是 AI 的长期记忆，用得越多、往里补得越多（项目背景/偏好/常用链接/惯用词），AI 就越准。这是整个体系唯一需要人工持续投入的地方。

## Phase 6 — 验收交付（含微信端到端实测）

**关键一步：从微信侧发起一次真实端到端**——让用户在微信里发一条真实消息（如转发一篇文章链接），你在电脑上自动执行入库，结果回微信。跑通才叫交付。

输出验收报告（HTML 或 Markdown）：
1. ✅/❌ 微信助理绑定 + 微信端实测
2. ✅/❌ 两个 connector 状态
3. ✅/❌ 三个 skill 装配 + 冒烟结果
4. ✅/❌ 任务表创建 + 测试任务写入
5. ✅/❌ 记忆文件生成
6. 交付「使用速查」卡片给用户：
   - **微信里**：转发群聊记录 → 自动总结+建任务；转发文章 → 静默入库；说「加个任务 xx」→ 进表；说「归档已阅」→ 清理收件箱
   - 微信掉线/无响应 → 助理设置里检查微信助理状态，必要时解绑重扫

## 失败处理

- 微信助理绑定卡在「绑定中」→ 确认 WorkBuddy 在运行、网络正常；关闭配置页重进；仍不行重启 WorkBuddy 再绑
- 微信消息无响应 → 检查助理设置里微信助理集成状态；必要时解绑重绑
- connector 连不上 → 停在该阶段引导重连，不跳过
- 用户没有飞书/ima 账号 → 引导注册（均免费）；实在不想用 ima → 该 skill 标记禁用，其余照常
- 全程不向用户索要任何明文密钥：微信扫码、connector 弹卡，token 由平台管理
