# 课程维护

在 gugu-py/lantian-law-course 中维护课程。每次网站修改都要同步到这个 GitHub 仓库。发布前运行 tests/smoke.py，核对现有部署版本。常规发布由 GitHub Actions 自动完成，手动发布使用 Cloudflare MCP，网站入口为 worker.js，正文模块为 public/index.html。发布后比对公开首页与已提交文件的 SHA-256。

保持旧学习进度和笔记兼容。区分真实案卷、媒体转述与教学假设。甲乙题干只呈现事实，理由和后果放入默认折叠的解析。新增题目或输入区时同时检查明暗主题及按题复制。不要提交任何凭证、真实学习笔记或浏览器配置。
