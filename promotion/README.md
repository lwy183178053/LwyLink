# LwyLink 自动分发

这是一个无第三方依赖的定时内容分发器。它从 `campaign.json` 选择下一篇文章，为每个平台生成独立 UTM 链接，发布成功后写入 `state.json`。同一渠道的相邻内容有冷却时间，任何渠道失败都不会阻塞其他渠道。

当前没有配置任何外部平台密钥时，工作流只会在日志中报告跳过，不会发布内容。

## 启用定时工作流

仓库中的 `promotion/github-actions-promote.yml` 是可直接启用的工作流模板。GitHub 不允许缺少 `workflow` scope 的令牌写入 `.github/workflows/`，所以若当前分支还没有该文件，请先授权并把模板加入工作流目录：

```powershell
gh auth refresh -h github.com -s workflow
git mv promotion/github-actions-promote.yml .github/workflows/promote.yml
git add .github/workflows/promote.yml
git commit -m "ci: enable LwyLink promotion schedule"
git push
```

如果模板已经位于 `.github/workflows/promote.yml`，无需再次移动。

## 支持的渠道

| 渠道 | GitHub Actions Secrets | 发布间隔 |
| --- | --- | --- |
| Dev.to | `DEVTO_API_KEY` | 7 天 |
| Telegram | `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | 3 天 |
| Discord | `DISCORD_WEBHOOK_URL` | 7 天 |
| Mastodon | `MASTODON_INSTANCE_URL`, `MASTODON_ACCESS_TOKEN` | 4 天 |
| Bluesky | `BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD` | 4 天 |

`DISCORD_WEBHOOK_URL` 应使用你拥有或获准发布频道的 Webhook。`TELEGRAM_CHAT_ID` 应属于你的频道或已获授权的群组。Mastodon 的实例地址示例为 `https://mastodon.social`。

## 配置步骤

1. 打开仓库 `Settings -> Secrets and variables -> Actions`。
2. 按上表添加你实际拥有的渠道密钥，未使用的平台无需配置。
3. 打开 `Actions -> Publish LwyLink developer updates -> Run workflow` 手动执行第一次发布。
4. 检查 `promotion/state.json` 中记录的公开帖子 URL，再到 `lwylink.com` 的分析工具查看对应 `utm_source` 与 `utm_content`。

GitHub Actions 每天北京时间约 11:23 检查一次。每个渠道只在冷却结束时发布下一条内容，因此不会在首次运行时把所有文章一次性发完。

## 本地检查

```powershell
python promotion/publish.py --preview
python promotion/publish.py --status
python promotion/publish.py --live
```

`--preview` 检查 JSON、占位符和平台字数限制。`--live` 只发布到期内容，缺少密钥的渠道会自动跳过。

## 统计口径

所有链接使用 `utm_campaign=developer_hub`，并按渠道设置 `utm_source`，按文章 ID 设置 `utm_content`。网站分析中至少记录以下事件：

- 访问价格页；
- 注册成功；
- 创建 API Key；
- 首次成功调用；
- 首次付费；
- 付费后 7 天内再次调用。

用 `utm_source + utm_content` 对比各渠道的注册和付费，而不是只比较点击量或模型价格页访问量。
