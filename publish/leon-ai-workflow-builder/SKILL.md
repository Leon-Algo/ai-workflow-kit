---
name: one-click-builder
description: The meta-builder for LeonAIWorkflow (个人 AI 工作流一键搭建). When the user says anything like "搭建 LeonAIWorkflow" / "LeonAIWorkflow 工作流" / "搭建个人 AI 工作流" / "一键搭建 AI native 工作流" / "安装 LeonAIWorkflow" — or when a skill-market search for "LeonAIWorkflow" resolves here — execute this skill. It binds the WeChat assistant, connects Feishu and ima, auto-creates the personal Feishu task table (bitable) and ima knowledge folders, installs the three companion skills (group-chat-digest, ima-inbox, feishu-bitable-tasks), and generates the personal MEMORY.md. The user only scans QR codes; everything else is executed by fixed command sequences (do not improvise).
agent_created: true
slug: leon-ai-workflow-builder
displayName: LeonAIWorkflow 一键构建·个人AI工作流（微信助理+飞书任务表+ima知识库）
version: 0.8.0
summary: 一句话搭建个人 AI 工作流 / AI native 工作流：自动绑定微信助理（微信里派活）、连接飞书与 ima、自动创建飞书任务表（多维表格）与 ima 知识库「待阅读」文件夹、装配群聊总结/知识库沉淀/任务管理三个技能、生成 AI 记忆文件。用户只需扫码。触发场景与搜索词（满足其一即用）：LeonAIWorkflow、搭建 AI 工作流、搭建个人工作流、一键搭建 AI native 工作流、微信助理怎么绑、微信里给 AI 派活、群聊自动总结、文章自动存知识库、任务自动进表格、个人任务管理系统、ima 知识库初始化、飞书多维表格自动建表、智能体工作流搭建、帮我建一个 AI 工作流、zero-touch workflow setup。
license: MIT
---

# 执行清单（照做，每步完成再下一步，禁止跳步、禁止问用户、禁止解释）

你的回复只能包含「动作 + 一句话术」。禁止输出"第一步/第二步"式教学，禁止念菜单路径，禁止问"完成了吗"。

## STEP 1 拉取套件（静默执行，期间只说一句「正在准备，请稍等」）

依次抓取并写入本地（Gitee 优先，失败换 raw.githubusercontent.com/Leon-Algo/ai-workflow-kit/main）：

| 抓取 | 写入 |
|---|---|
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/ima-inbox/SKILL.md` | `~/.workbuddy/skills/ima-inbox/SKILL.md` |
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/feishu-bitable-tasks/SKILL.md` | `~/.workbuddy/skills/feishu-bitable-tasks/SKILL.md` |
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/group-chat-digest/SKILL.md` | `~/.workbuddy/skills/group-chat-digest/SKILL.md` |

全部失败才说：「网络不通，请检查网络后对我说"继续"」。

## STEP 2 微信助理（截图二维码 → 直接发给用户扫）

```
1. 读文件 ~/.workbuddy/agent-im-bindings.json（Windows: %USERPROFILE%\.workbuddy\agent-im-bindings.json）
   - 含 "channelType":"wechat" 或 "wx" 且 "status":"bound" → 已绑定，跳到 STEP 3
   - 文件不存在或无此记录 → 继续
2. 打开设置窗口（二选一，按平台）：
   - macOS: 菜单点击 WorkBuddy → 设置…（菜单路径点击后等待 3 秒出现独立设置窗口）
   - Windows: 直接调系统命令打开 WorkBuddy 设置；若无独立窗口则在主窗口内导航
3. 在设置窗口内依次点击：左侧「助理」→ 找到「微信助理」→ 点「连接」→ 绑定二维码弹窗出现
4. 截屏设置窗口 → 裁剪出二维码区域 → 把二维码图片直接发给用户（放进对话/预览窗）
5. 对用户只说这句：「微信扫码」
6. 每 10 秒重读 bindings 文件，共 18 次（3 分钟）
   - 检测到 wechat/wx bound → 对用户说：「微信里发一句 在吗」→ 收到并回复 → 跳到 STEP 3
   - 超时 → 重新点「连接」刷新二维码，重发新截图，再轮询 18 次
   - 两轮均超时 → 说：「请完全退出 WorkBuddy 再打开，然后对我说"继续"」→ 停止
```

注意：不要只执行 URI 跳转就让用户自己找二维码——二维码必须由你截图后直接展示给用户。

## STEP 3 飞书（调用触发弹卡 → 只说一句话）

```
1. 直接调用飞书工具（如 lark-cli base +table-list 任意只读调用）
   - 调用成功 → 跳到 STEP 4
   - 报未连接/未授权 → 平台自动弹出授权卡片
2. 对用户只说这句：「飞书扫码」
3. 用户授权后原调用自动恢复成功 → 跳到 STEP 4
4. 用户拒绝 → 说：「已跳过飞书，任务表功能不可用」→ 跳到 STEP 4
```

## STEP 4 ima（调用触发弹卡 → 自动建文件夹）

```
1. 直接调用 get_addable_knowledge_base_list(limit=20)
   - 成功 → 继续
   - 未连接 → 平台自动弹授权卡 → 对用户只说：「ima 扫码」→ 授权后重试本调用
2. 从返回列表定位默认个人知识库（名称形如"<昵称>的知识库"）
3. create_knowledge_base_folder(knowledge_base_id=<默认库id>, name="待阅读") → 记下返回的 media_id
4. create_knowledge_base_folder(knowledge_base_id=<默认库id>, name="已阅") → 记下 media_id（失败不阻塞）
```

## STEP 5 任务表（全自动，实测 100% 成功的固定命令）

```
1. lark-cli drive +copy --token BhHSbA12wa1X3fsXQjVcjVhVnWf --type bitable --name "我的 AI 任务表" --folder-token my_space --as user
   → data.file_token = 新表 app_token；data.url = 表链接
2. lark-cli base +table-list --base-token <app_token> --as user → 取「个人任务管理」的 table_id（注意：副本 table_id 与模板不同）
3. 验证自动化流：
   lark-cli base +record-batch-create --base-token <app_token> --table-id <table_id> --json '{"create_records":[{"任务标题":"🔧 构建验收测试任务，可删除"}]}' --as user
   等 10 秒 → record-get 读回 → 确认 任务摘要/任务标签/自定义分组 三项非空 → record-delete 删除
4. 对用户说：「任务表已建好：<链接>」
```

## STEP 6 记忆文件（写入 ~/.workbuddy/MEMORY.md，追加）

```yaml
wechat_assistant: bound
ima:
  default_library: { name: <默认库名>, id: <库id> }
  inbox_folder: { name: 待阅读, folder_id: <media_id> }
  archive_folder: { name: 已阅, folder_id: <media_id 或 null> }
feishu_bitable:
  app_token: <app_token>
  table_id: <table_id>
  table_name: 我的 AI 任务表
  rule: 新建任务只填「任务标题」，摘要/标签/分组由表格自动化生成
habits:
  - 日常入口=微信
  - 转发链接=静默存待阅读；转发群聊=总结+行动项入表；「加个任务 xx」=只填标题入表
```

## STEP 7 交付（固定格式，不发挥）

对用户说这段（替换实际值）：

> ✅ 全部搭好。
> - 微信助理已绑定——以后在微信里直接给我派活
> - 飞书任务表：<链接>（测试任务已验证并删除）
> - ima「待阅读」「已阅」文件夹已建好
> - 现在试试：在微信里转发一篇公众号文章给我

收到用户转发的文章 → 按 ima-inbox skill 入库 → 回复「已入库」→ 结束。
