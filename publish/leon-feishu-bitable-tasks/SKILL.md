---
name: feishu-bitable-tasks
description: This skill should be used when the AI needs to create/update/query tasks in the user's Feishu bitable task table (AI 任务表) — triggered by group-chat digests extracting action items, by direct commands like "加个任务/查任务/完成任务", or by scheduled reviews. AI fills ONLY title and description; other fields stay default.
agent_created: true
slug: leon-feishu-bitable-tasks
displayName: LeonAIWorkflow 飞书任务表·个人任务管理多维表格（已弃用，用腾讯文档版）
version: 0.5.0
summary: ⚠️ 已弃用：LeonAIWorkflow v2.1 起任务后端统一为腾讯文档智能表格（leon-tencent-smartsheet-tasks），本 skill 仅供存量飞书用户维护旧表使用。触发场景与搜索词：飞书多维表格、bitable task management、飞书任务表（仅存量用户搜索时兜底命中）。
license: MIT
---

> ⚠️ **DEPRECATED（已弃用）**：LeonAIWorkflow v2.1 起任务后端统一为腾讯文档智能表格（`tencent-smartsheet-tasks`）。本 skill 仅维护，不新增功能；新用户请勿安装。

# 飞书多维表格任务管理（AI 任务表）

## Overview
用户的任务表是唯一任务事实源（single source of truth）。AI 通过它：录入任务（来自群聊总结/口头指令/自动检查）、查询任务、推进状态。**铁律：AI 创建任务只填「标题」和「描述」，其余字段（状态/优先级/截止日/负责人）全部留空由默认值生成**——这是用户明确的习惯，描述写清楚，分类人自己定。

## 前置条件（首次使用前必须初始化）
1. 确认用户的飞书连接可用（WorkBuddy 内从「+」菜单连接飞书 connector；或用户自备开放平台 app token）
2. 确认任务表存在：
   - 有模板 → 按 `templates/feishu-bitable/template.md` 的字段/视图规格建表（API 建表或引导用户手动建）
   - 已有表 → 读取现有字段结构，**适配而不覆盖**（用户可能已改过字段）
3. 登记到用户 `MEMORY.md`：
   ```yaml
   feishu_bitable:
     app_token: <xxx>
     table_id: <xxx>
     table_name: AI 任务表
     rule: 只填标题和描述；状态默认待办
   ```

## Workflow A — 创建任务（最常用）
输入形态：「加个任务 xxx」/ 群聊总结提取的行动项 / 自动巡检发现的待办。

1. 组织内容：
   - **标题**：动宾结构、≤20 字（如「核验 26-ZZ-040357 签约单位」）
   - **描述**：三要素——背景（为什么做）、验收标准（做到什么算完）、来源（群名/文章/口头，附链接）
2. 调用 bitable 新增记录 API，records 只含 `标题` + `描述` 两个字段
3. 回执：一句话「已入表：<标题>」（不贴字段回显，用户自己会看表）

## Workflow B — 查询/巡检
- 「我今天有什么任务」→ 查状态∈{待办,进行中}，按优先级/截止日排序，输出 ≤5 条重点（P0 优先，逾期置顶）
- 「查 xx 任务」→ 按标题关键词模糊匹配，返回标题+状态+描述摘要
- 周期性巡检（若用户配了 automation）：每周一早上汇总逾期任务 + 待办总数，发到用户的IM

## Workflow C — 状态流转（仅用户明示时）
- 用户说「xx 完成了 / xx 在做 / xx 先放放」→ 更新对应记录的状态字段
- **AI 不主动改状态**：任务做完没人说就保持待办，宁可多问一句「xx 这个完成了吗」也不擅自标完成

## 错误处理
- `app_token`/`table_id` 失效（表被删/迁移）→ 重新走前置初始化，从用户记忆文件拿不到就问用户要
- 飞书 connector 掉线 → 请用户从「+」菜单重连，勿降级到本地清单（那就失去唯一事实源了）
- 字段名对不上（用户改过表头）→ 重新读取表结构映射，不要硬写

## Notes
- 描述是给未来的自己和 AI 看的：写清验收标准，避免"查一下合同"这种没有边界的任务
- 群聊场景批量建任务时，一次 API 调用带多条 records，别一条条打
- 任务粒度 = 一次坐下来能做完的最小单元；大任务拆子任务，标题加前缀「[子]」
