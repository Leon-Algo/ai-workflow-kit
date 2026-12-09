# 贡献指南

欢迎改造与回灌。三个原则：

1. **Skill 是给 AI 读的**：改 SKILL.md 时用 AI 的视角校对——指令是否无歧义、错误路径是否有兜底、是否有可执行的验证步骤。
2. **经验写进 SKILL.md 的 Notes/Known limitations**：踩过的坑（如 ima 数组序列化 bug 的绕行方案）比功能更值钱。
3. **铁律不可破坏**：
   - AI 建任务只填标题和描述
   - ima 静默收件不追问
   - 群聊总结宁缺毋滥
   - 一键构建失败即停，不半装配

提 PR 前用你自己的 agent 完整跑一遍 one-click-builder，确认五个 Phase 全绿。
