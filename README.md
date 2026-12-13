# 法理初阶 · 蓝天格锐案

[在线学习](https://lantian-law-course.gu33gu.workers.dev/) · [概念库](https://lantian-law-course.gu33gu.workers.dev/#concepts) · [案件档案](https://lantian-law-course.gu33gu.workers.dev/#case)

面向初学者的中文法律自学网站，以中国内地与英格兰及威尔士为主要法域。6 小时核心课包含 18 个情境和 6 份动笔练习。另有逐情境读卷题与 3 小时律所模拟实训。

64 张概念卡各有一组甲乙案例。请先自行判断，再打开解析核对理由和实际法律后果。案例为教学假设，真实案件材料单列出处。法律规则需结合具体日期、法域和程序核对。

## 本地使用

用浏览器打开 public/index.html，或在仓库根目录运行以下命令。

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory public
```

打开 http://127.0.0.1:8080/ 。进度、主题与笔记存放在当前浏览器。“复制给 AI”会复制本题文本、选项、参考解析、材料链接及已填写的本题答案。网站不调用外部 AI。请勿输入真实客户、身份、账户及其他保密资料。

## 测试

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/smoke.py
```

可以通过 CHROMIUM_PATH 指定本地 Chromium 可执行文件。测试会在临时浏览器环境内用本机 HTTP 服务检查不同屏幕宽度、明暗主题、概念卡、笔记与剪贴板。

## 维护与部署

public/index.html 是课程的单文件源码。worker.js 为 Cloudflare Workers 入口，通过模块上传 API 将 public/index.html 作为 text/plain 模块随入口一起上传。发布时保持模块路径与 import 一致。直接托管 public 目录也可以运行课程。

同步到 main 的网页、入口、部署脚本或工作流变更会触发 GitHub Actions。工作流先在 Chromium 中测试，再通过 Cloudflare Workers API 更新既有 Worker，最后核对线上首页与本次提交的 SHA-256。手动维护仍使用 Cloudflare MCP，避免和工作流同时部署。

### 首次启用

在 [Actions secrets](https://github.com/gugu-py/lantian-law-course/settings/secrets/actions) 添加两个 Repository secrets。

- `CLOUDFLARE_ACCOUNT_ID` 填写现有 Worker 所在的 Cloudflare 账户 ID。
- `CLOUDFLARE_API_TOKEN` 填写仅限该账户、具有 Workers Scripts 编辑权限的 API 令牌。请勿提交令牌或使用全局 API Key。

在 [部署工作流](https://github.com/gugu-py/lantian-law-course/actions/workflows/deploy.yml) 选择 Run workflow 和 main。缺少密钥或课程测试失败时会停止上传。若上线校验失败，上传可能已经生效，请核查实际版本，必要时在 Cloudflare 回滚。恢复源码时也应在 main 上撤销对应变更。
