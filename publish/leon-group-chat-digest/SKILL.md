---
name: group-chat-digest
version: 0.5.0
description: This skill should be used when the user forwards WeChat/IM group-chat history (inline text or exported transcript files). It produces ONLY a blunt, human-sounding digest organized by topic clusters — no task creation, no knowledge-base archiving. Pure summary, nothing stored.
agent_created: true
slug: leon-group-chat-digest
displayName: LeonAIWorkflow 群聊总结·微信群聊记录纯要点提炼
summary: 转发群聊记录即触发：只做极简干货摘要（像群友转述、不注水、分话题簇），纯总结不存储——不建任务、不入知识库，用户明确要求才另调对应技能。触发场景与搜索词（满足其一即用）：群聊总结、群总结、聊天记录总结、聊天记录提炼、群消息分析、群聊复盘、提取群聊要点、群里聊了什么、会议纪要、微信群聊天记录导出总结、group chat summary。
license: MIT
---


## 指令判别边界

用户粘贴的内容先判别：是群聊记录（含多名发言者/时间线）→ 走本 skill；是单条指令（"加个任务""总结这篇"）→ 按对应 skill 处理，不跑群聊总结流程。


# 群聊总结 → 纯要点提炼（只总结，不存储）

## Overview
用户把群聊记录转发过来 = 不想自己看。这个 skill 只做一件事：
**总结**：极简、直白、像群友转述的干货摘要（不是 AI 八股）。
不做任务入表、不做 ima 入库——那些是独立指令，用户明说才做。

## Workflow

### Step 1 — 读全量 transcript
- 输入两种形态：内联文本 / 导出目录里的 `聊天记录.txt`。先按时间线扫一遍，识别话题簇（一个话题≈几条连续消息）。
- 识别发言结构（三式兼容，自动判断）：
  ① `昵称: 内容`（单行式）
  ② `[HH:MM:SS] 昵称: 内容` / `昵称 [HH:MM:SS]: 内容`（方括号式）
  ③ 微信官方导出式：`2027-01-01 10:01:22 昵称` 单独一行，正文在后续行（无时间戳行全部归上一条发言人，直到下一条时间行）
- 图片/表情/语音标记为占位（[图片][语音]），不猜内容；摘要末尾附一行「另有未读信息 N 条（图片/语音）」，让用户知道有多少内容未被总结。

### Step 2 — 写总结（核心，文风铁律）
- **每条要点 ≤2 行，越直白越好，像群友转述，禁止 AI 腔**（"值得注意的是""综上所述"一律不要）。
- 按话题簇分组，每簇一个小标题（如「反重力额度实战」「服务器选型争论」）。
- **宁缺毋滥**：寒暄、表情包、玩梗、无信息量闲聊一律不写。判断标准：这条信息用户看了能不能"利用"或"学到"？不能就不写。纯水群 3 行收尾，干货群最多 15 行，不许注水。
- 只保留四类：实用经验/踩坑结论、工具/教程分享、重要新闻/政策变动、有价值的不同意见。

### Step 3 — 交付
直接输出摘要正文，不加"已入表/已入库"之类的存储回执（本 skill 不做任何存储）。

## 边界（用户明说才做，默认不做）
- 用户在总结后明确说「这些做成任务」→ 调用 `tencent-smartsheet-tasks` skill 逐条入表
- 用户明确说「把这几个链接存一下」→ 调用 `ima-inbox` skill 入库
- 用户不说话 → **什么都不存**。宁可少做，不可多做。

## Notes
- 总结使命 = 帮用户省时间。"无值得关注"就明说，不硬凑。
- 用户说「连图片一起总结」→ 需用户提供图片文件路径，逐张用视觉模型读。