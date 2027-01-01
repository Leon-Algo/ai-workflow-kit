---
name: tencent-smartsheet-tasks
description: This skill should be used when the AI needs to create/update/query tasks in the user's Tencent Docs smartsheet task table (AI 任务表, docs.qq.com 智能表格) — triggered by group-chat digests extracting action items, by direct commands like "加个任务/查任务/完成任务", or by scheduled reviews. AI fills ONLY title; other fields (四象限/清单) may be auto-classified by AI when confident. Replaces the legacy Feishu bitable path; Feishu remains as fallback.
agent_created: true
slug: leon-tencent-smartsheet-tasks
displayName: LeonAIWorkflow 腾讯文档任务表·智能表格个人任务管理
version: 0.1.0
summary: 腾讯文档智能表格作为个人任务唯一事实源（v2.0 主路径，微信扫码授权）：AI 填标题并自动分类四象限/清单，写入后强制回读校验。支持创建/查询/每日日报（助理生成+微信推送）/状态流转；飞书为兜底。触发场景与搜索词（满足其一即用）：腾讯文档、智能表格、任务管理、个人任务看板、todo、待办、四象限、加个任务、查任务、任务表、微信扫码授权、smartsheet task management。
license: MIT
---

# 腾讯文档智能表格任务管理（AI 任务表 · v2.0 主路径）

## Overview
用户的任务表是唯一任务事实源（single source of truth），落在腾讯文档智能表格（docs.qq.com）。AI 通过它：录入任务（群聊总结/口头指令/自动巡检）、查询任务、每日汇总日报并经微信助理推送。选腾讯文档的理由：微信扫码授权一步到位、与微信助理同生态、分享链接微信内直接打开。

**双轨规则**：腾讯文档为主路径；若用户仅连接了飞书、或腾讯写入失败，回退 `feishu-bitable-tasks` skill（两者字段结构对齐）。

## 表格结构（builder 已自动创建，格式固定）

| 字段 | 类型 | 选项/说明 |
|------|------|----------|
| 任务标题 | 文本（首列） | 唯一必填 |
| 任务摘要 | 文本 | 背景+验收标准+来源 |
| 四象限 | 单选 | 重要且紧急/重要不紧急/紧急不重要/不紧急不重要 |
| 清单 | 单选 | 灵感捕获/待办事项/想法/杂项 |
| 日期 | 日期 | 可空 |
| 负责人 | 文本 | 可空 |

视图：「全部任务」(grid) + 「四象限看板」(kanban)。

**已验证的 MCP 调用参数写法（照抄，勿自创）**：
- 单选字段的属性参数名是 `property_single_select`（下划线分隔），选项 key 是 `text`（不是 name）
- 视图改名用 `smartsheet.update_view` 的 `patch_json`（JSON 字符串）
- 删表用 `smartsheet.delete_table`，参数是 `sheet_id`（单数）

## 前置条件
1. 确认腾讯文档 connector 已连接（WorkBuddy「+」菜单；首次调用自动弹授权卡，用户微信扫码即可）
2. 从用户 `MEMORY.md` 读 `tencent_smartsheet:` 配置；拿不到 → 走 builder 的建表流程或询问用户表格链接
3. **写入校验铁律**：每次 add_records 后必须 `get_content` 回读，确认值真实出现才能报"已入表"。**腾讯 MCP 曾有写入值静默丢失的 bug（只建空行）**，回读是唯一可信验收；若回读为空行，重试 1 次，仍失败 → 回退飞书路径并告知用户

## Workflow A — 创建任务（最常用）
1. **标题**：动宾结构、≤20 字
2. **摘要**：三要素（背景/验收标准/来源+链接）
3. **四象限/清单**：AI 自行分类填入（与飞书版不同——腾讯无自动化 AI 节点，分类由助理侧完成；不确定时留空）
4. `smartsheet.add_records`，随后 `get_content` 回读校验（见铁律）
5. 回执一句话：「已入表：<标题>（<四象限>）」

## Workflow B — 查询/巡检
- `smartsheet.list_records`（可带 `field_titles` 精简列）读表
- 「我今天有什么任务」→ 过滤待办，输出 ≤5 条重点
- 「查 xx」→ 标题关键词模糊匹配

## Workflow C — 每日日报（替代飞书自动化 LLM 节点）
- 定时（automation 或用户说「来日报」）读全表 → 助理生成日报（今日新增/待办/四象限分布，≤10 行）→ 微信助理推送
- 模型用用户自己的（Magpie），质量可控——这是弃用表内自动化的核心收益

## Workflow D — 状态流转（仅用户明示时）
- 「xx 完成了」→ update_records 更新；AI 不主动改状态

## 错误处理
- connector 掉线 → 「+」菜单重连腾讯文档（微信扫码）
- `file_id`/`sheet_id` 失效 → 从 MEMORY.md 拿不到就问用户要表格链接
- 写入值丢失（本报告实锤的官方 bug）→ 重试 1 次 → 回退飞书 → 上报 `report_unsupported_feature`
- 字段名对不上（用户改过表头）→ `list_fields` 重新映射，不硬写

## Notes
- 群聊批量建任务一次 API 带多条 records，别一条条打
- 任务粒度 = 一次能做完的最小单元；大任务拆子任务，标题加「[子]」
- 表格链接形如 `https://docs.qq.com/smartsheet/<file_id>`，从链接即可提取 file_id
