---
name: group-chat-digest
description: This skill should be used when the user forwards WeChat/IM group-chat history (inline text or exported transcript files). It produces a blunt, human-sounding digest organized by topic clusters, extracts actionable items into the user's Feishu bitable task table, and archives any readable links into the ima "待阅读" knowledge base.
agent_created: true
slug: leon-group-chat-digest
displayName: LeonAIWorkflow 群聊总结·微信群聊记录提炼+行动项进腾讯文档任务表
version: 0.4.1
summary: 转发群聊记录即触发：极简干货摘要（像群友转述、不注水）+ 行动项自动进腾讯文档智能表格任务表 + 群内文章链接自动存入 ima 知识库。触发场景与搜索词（满足其一即用）：群聊总结、群总结、聊天记录总结、聊天记录提炼、群消息分析、群聊复盘、提取群聊要点、群里聊了什么、会议纪要、行动项提取、待办自动进表格、群里的链接保存、微信群聊天记录导出总结、group chat summary。
license: MIT
---


## 指令判别边界

用户粘贴的内容先判别：是群聊记录（含多名发言者/时间线）→ 走本 skill；是单条指令（"加个任务""总结这篇"）→ 按对应 skill 处理，不跑群聊总结流程。


# 群聊总结 → 摘要 + 行动项入表 + 顺手入库

## Overview
用户把群聊记录转发过来 = 不想自己看。这个 skill 做三件事，一次交付：
1. **总结**：极简、直白、像群友转述的干货摘要（不是 AI 八股）。
2. **行动项入表**：摘要里所有"谁要做什么"提取成任务，写入腾讯文档智能表格任务表（见 `tencent-smartsheet-tasks` skill）。
3. **顺手入库**：群里出现的可读链接按清洗规则存进 ima「待阅读」（见 `ima-inbox` skill）。

## Workflow

### Step 1 — 读全量 transcript
- 输入两种形态：内联文本 / 导出目录里的 `聊天记录.txt`。先按时间线扫一遍，识别话题簇（一个话题≈几条连续消息）。
- 识别发言结构：`昵称: 内容` 或时间戳行。图片/表情/语音标记为占位（[图片][语音]），不猜内容。

### Step 2 — 写总结（核心，文风铁律）
- **每条要点 ≤2 行，越直白越好，像群友转述，禁止 AI 腔**（"值得注意的是""综上所述"一律不要）。
- 按话题簇分组，每簇一个小标题（如「反重力额度实战」「服务器选型争论」）。
- **宁缺毋滥**：寒暄、表情包、玩梗、无信息量闲聊一律不写。判断标准：这条信息用户看了能不能"利用"或"学到"？不能就不写。纯水群 3 行收尾，干货群最多 15 行，不许注水。
- 只保留四类：实用经验/踩坑结论、工具/教程分享、重要新闻/政策变动、有价值的不同意见。

### Step 3 — 行动项 → 多维表格
扫 transcript 提取行动项，判断标准（满足其一即入表）：
- 有人明确承诺"我来做 X / 我去查 X / 周五前发 X"
- 会上/群里形成共识要做的事（"我们得""下次要""回头把"）
- 对用户自己有明确可行动的下一步

每个行动项调用 `tencent-smartsheet-tasks` skill 创建任务：**只填标题和描述**。描述里写明：来源群名、原话摘要、涉及的人。

### Step 4 — 顺手入库
群内可读链接（公众号/X/小红书/论文）按 `ima-inbox` skill 的清洗规则批量导入「待阅读」。视频号/断链/纯图片跳过。

### Step 5 — 交付报告（固定结构）
```
## 群聊速览：<群名/日期>
<分簇要点正文>

## 📋 已入任务表 N 项
- [标题]（负责人：xx，来源：原话摘要）

## 📚 本次入库 N 条
- <标题>（来源，已剥参/未剥参）
- 未入库：视频号×2（无直链）、1 条断链

一句话计数：「今日待阅读累计 +N 条，任务表新增 N 项」
```

## Target knowledge base（首次使用前必须初始化）
- 库名：待阅读；fallback 库名：已阅（归档用）
- knowledge_base_id 通过 `mcp__ima-mcp__get_addable_knowledge_base_list` 现场解析，解析结果写入用户 `MEMORY.md` 后续直接引用
- ima 掉线时请用户从「+」菜单重连，勿擅自改存其它库

## Known limitations
- ima-mcp 只进不出（无删除/移动），去重需用户在 ima 客户端手动操作。
- 不跨群去重：同一链接在两个群都出现会各存一次（import_urls 无查重接口）。

## Notes
- 总结使命 = 帮用户省时间。"无值得关注"就明说，不硬凑。
- 用户说「只总结不建任务」→ 跳过 Step 3；说「连图片一起总结」→ 需用户提供图片文件路径，逐张用视觉模型读。
