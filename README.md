<div align="center">

<img src="./assets/logo.svg" width="84" height="84" alt="LwyLink Logo" />

# LwyLink · 一站式大模型 API 聚合中转网关

**一个 API Key，无缝接入 OpenAI · Google Gemini · DeepSeek · Kimi 旗舰大模型**  
价格公开透明 · 实时对标官价 · 国内直连 · 最低约官价 **0.15 折** 起

[![Website](https://img.shields.io/badge/官网入口-lwylink.com-0d9488?style=flat-square&logo=googlechrome&logoColor=white)](https://lwylink.com)
[![Live Pricing](https://img.shields.io/badge/实时价目表-官价对比-059669?style=flat-square&logo=cashapp&logoColor=white)](https://lwylink.com/pricing)
[![Protocol](https://img.shields.io/badge/协议兼容-OpenAI%20%2F%20Responses-2563eb?style=flat-square)](https://lwylink.com)
[![Status](https://img.shields.io/badge/服务状态-在线运行-10b981?style=flat-square)](https://lwylink.com)
[![Developer Guide](https://img.shields.io/badge/开发者指南-Base%20URL%20与接入检查-334155?style=flat-square&logo=readthedocs&logoColor=white)](https://lwy183178053.github.io/LwyLink/)
[![Visitors](https://visitor-badge.laobi.icu/badge?page_id=lwy183178053.LwyLink)](https://github.com/lwy183178053/LwyLink)

<p>
  <a href="https://lwylink.com"><b>🌐 立即注册使用</b></a>
  &nbsp;·&nbsp;
  <a href="https://lwylink.com/pricing"><b>📊 查看实时价格与官价对比</b></a>
  &nbsp;·&nbsp;
  <a href="#quick-start"><b>⚡ 1 分钟快速接入</b></a>
  &nbsp;·&nbsp;
  <a href="#clients"><b>🔌 客户端配置</b></a>
</p>

</div>

---

## 🌟 核心优势

- **💰 极低折扣，公开透明**：提供免登录公开的[在线实时价目表](https://lwylink.com/pricing)，接入实时汇率，逐项对比「本站价格 vs 官方原价」，支持 **人民币 / 美元 / 双币** 自由切换，拒绝暗箱倍率。
- **🔌 标准 OpenAI 协议，一行代码迁移**：全面兼容 OpenAI `Chat Completions` 与 `Responses` 接口，仅需修改 `base_url` 和 `api_key`，即可无缝对接各类 SDK、Agent 框架与编程 IDE。
- **⚡ 双档位通道按需选择**：OpenAI 旗舰系列提供 **普通通道（0.10×，约官价 0.15 折）** 与 **稳定通道（0.15×，约官价 0.22 折）**，兼顾极限性价比与高并发稳定性。
- **🧠 主流旗舰模型一站覆盖**：聚合 OpenAI GPT 系列（含多模态绘图）、Google Gemini、DeepSeek、Kimi 等国内外顶尖模型，一个账号统一按量计费，无需折腾海外信用卡与多平台账单。
- **🚀 国内直连低延迟**：针对国内网络环境优化，支持流式输出（SSE）、上下文缓存（Prompt Caching）与工具调用（Function Calling），适合高频 AI 编程与自动化工作流。

---

## 📊 热门模型价格一览（每 1M Tokens）

> 实时模型列表、最新汇率折算、缓存读写价与完整通道状态请查看在线页面：👉 **[https://lwylink.com/pricing](https://lwylink.com/pricing)**

| 厂商 | 模型名称 | 通道分组 | 倍率 | 本站输入 / 输出（人民币） | 官方原价参考（人民币） | 约合折扣 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **OpenAI** | `gpt-6.3-astra` | 普通 ChatGPT | `0.10×` | **¥0.80 / ¥4.00** | ¥53.51 / ¥267.54 | **约 0.15 折**（省 98.5%） |
| **OpenAI** | `gpt-6.3-astra` | 稳定 ChatGPT | `0.15×` | **¥1.20 / ¥6.00** | ¥53.51 / ¥267.54 | **约 0.22 折**（省 97.8%） |
| **OpenAI** | `gpt-6.2-sol` | 普通 ChatGPT | `0.10×` | **¥0.20 / ¥1.00** | ¥13.38 / ¥66.89 | **约 0.15 折**（省 98.5%） |
| **OpenAI** | `gpt-6.1-sol` | 稳定 ChatGPT | `0.15×` | **¥0.30 / ¥1.50** | ¥13.38 / ¥66.89 | **约 0.22 折**（省 97.8%） |
| **OpenAI** | `gpt-image-2.6-flare` / `sunburst` | 稳定 ChatGPT | `0.15×` | **1K ¥0.06 · 2K ¥0.10 · 4K ¥0.14 / 张** | ¥0.40 ~ ¥0.94 / 张 | **约 1.5 折（按张）** |
| **Google** | `gemini-4-neon` | Gemini | `0.60×` | **¥1.80 / ¥9.00** | ¥20.07 / ¥100.33 | **约 0.90 折**（省 91.0%） |
| **Google** | `gemini-4-helium` | Gemini | `0.60×` | **¥0.90 / ¥4.50** | ¥10.03 / ¥50.16 | **约 0.90 折**（省 91.0%） |
| **DeepSeek** | `deepseek-v4-pro` | DeepSeek | `0.20×` | **¥1.77 / ¥5.30** | ¥8.83 / ¥26.49 | **2.0 折**（省 80.0%） |
| **DeepSeek** | `deepseek-v4.1-flash` | DeepSeek | `0.20×` | **¥0.40 / ¥1.61** | ¥2.01 / ¥8.03 | **2.0 折**（省 80.0%） |
| **Kimi** | `kimi-k3.1-pro` | Kimi | `0.23×` | **¥2.99 / ¥15.64** | ¥13.00 / ¥68.00 | **2.3 折**（省 77.0%） |
| **Kimi** | `kimi-k3.2-flash` | Kimi | `0.23×` | **¥0.46 / ¥1.84** | ¥2.00 / ¥8.00 | **2.3 折**（省 77.0%） |

*注：美元汇率随国际实时汇率波动，表中数据为参考快照，实际计费与新增模型请以 [lwylink.com/pricing](https://lwylink.com/pricing) 实时展示为准。*

---

<a id="quick-start"></a>

## ⚡ 快速开始 (Quick Start)

1. 前往官网 **[https://lwylink.com](https://lwylink.com)** 注册账号并在控制台生成你的 `API Key`（`sk-...`）。
2. 将客户端或代码中的接口地址设置为：
   ```text
   Base URL: https://lwylink.com/v1
   ```
   *(备用接口域名同步支持：`https://api.lwylink.com/v1`)*

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    api_key="sk-替换为你的LwyLink密钥",
    base_url="https://lwylink.com/v1",
)

response = client.chat.completions.create(
    model="gpt-6.3-astra",
    messages=[
        {"role": "system", "content": "你是一个专业、简洁的 AI 编程助手。"},
        {"role": "user", "content": "用 Python 写一个快速排序，并说明时间复杂度。"},
    ],
    stream=True,
)

for chunk in response:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

### Node.js / TypeScript

```ts
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: "sk-替换为你的LwyLink密钥",
  baseURL: "https://lwylink.com/v1",
});

const completion = await client.chat.completions.create({
  model: "deepseek-v4-pro",
  messages: [{ role: "user", content: "你好，请介绍一下你自己。" }],
});

console.log(completion.choices[0].message.content);
```

### cURL

```bash
curl https://lwylink.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-替换为你的LwyLink密钥" \
  -d '{
    "model": "gpt-6.2-sol",
    "messages": [{"role": "user", "content": "Hello, LwyLink!"}]
  }'
```

---

<a id="clients"></a>

## 🔌 主流 AI 编程工具与客户端配置

只要支持 **OpenAI Compatible API** 的客户端均可直接开箱即用：

| 工具 / 客户端 | 推荐配置方式 |
| :--- | :--- |
| **Codex CLI / OpenAI 兼容 CLI** | 设置 `OPENAI_BASE_URL=https://lwylink.com/v1` 与 `OPENAI_API_KEY=sk-...` |
| **Cline / Roo Code / Continue** | API Provider 选 `OpenAI Compatible`，Base URL 填 `https://lwylink.com/v1`，填入 Key 与模型名 |
| **Cursor** | 在 Settings → Models 中开启 `Override OpenAI Base URL`，填入 `https://lwylink.com/v1` |
| **Cherry Studio / ChatBox** | 添加自定义 OpenAI 服务商，API 地址填 `https://lwylink.com/v1`，可一键拉取模型列表 |
| **LobeChat / NextChat / Open WebUI** | 填入接口地址 `https://lwylink.com/v1` 及 API Key 即可直接对话与调用工具 |

---

## ❓ 常见问题 (FAQ)

<details>
<summary><b>1. 「普通 ChatGPT (0.10×)」和「稳定 ChatGPT (0.15×)」有什么区别？</b></summary>

- **普通通道（0.10×）**：极致性价比，适合日常对话、轻中度开发与脚本测试。
- **稳定通道（0.15×）**：更高稳定性与更全模型覆盖（包含多模态绘图模型），适合重度 AI 编程、长时间 Agent 工作流与生产环境调用。
</details>

<details>
<summary><b>2. 支持 Prompt Caching（提示词缓存）和长上下文吗？</b></summary>

支持。各模型上下文窗口与缓存读写折扣均在 [实时价目表](https://lwylink.com/pricing) 公开标注，配合 Cline / Codex / Cursor 等长上下文编程工具可进一步大幅省钱。
</details>

<details>
<summary><b>3. 为什么调用返回 401 / 404？</b></summary>

- `401`：请检查 API Key 是否完整复制、账号余额是否充足，以及 Key 对应的分组权限是否包含当前模型。
- `404`：请检查 `Base URL` 是否多了或少了 `/v1`（部分客户端会自动拼接 `/v1`，此时只需填写 `https://lwylink.com`），以及模型名称是否与 [价目表](https://lwylink.com/pricing) 完全一致。
</details>

---

## 🤝 交流与渠道合作

- 官网控制台：[https://lwylink.com](https://lwylink.com)
- 实时价目表：[https://lwylink.com/pricing](https://lwylink.com/pricing)
- 问题反馈 / 新模型需求 / 下游大额合作：欢迎直接在本仓库提交 **[GitHub Issue](https://github.com/lwy183178053/LwyLink/issues)**，我们会第一时间响应。

---

<div align="center">

如果 **LwyLink** 帮你省下了可观的 Token 费用，欢迎点个 **⭐ Star** 支持一下！

</div>
