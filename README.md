<div align="center">

<img src="./assets/logo.svg" width="84" height="84" alt="LwyLink Logo" />

# LwyLink · 一站式大模型 API 聚合中转网关

**一个 API Key，无缝接入 OpenAI · Anthropic Claude · Google Gemini · DeepSeek · GLM · Kimi · MiniMax**  
价格公开透明 · 实时对标官价 · 模型验真与权威榜单 · 双域名热备 · 最低约官价 **0.15 折** 起

[![Website](https://img.shields.io/badge/官网入口-lwylink.com-0d0c0b?style=flat-square&logo=googlechrome&logoColor=white)](https://lwylink.com)
[![Live Pricing](https://img.shields.io/badge/实时价目表-24%20模型%20·%208%20通道-059669?style=flat-square)](https://lwylink.com/pricing)
[![Leaderboard](https://img.shields.io/badge/模型排行榜-LMArena%20%2F%20Epoch%20ECI-2563eb?style=flat-square)](https://lwylink.com/leaderboard)
[![Protocol](https://img.shields.io/badge/协议兼容-OpenAI%20%2F%20Responses%20%2F%20Messages-334155?style=flat-square)](https://lwylink.com)
[![Developer Guide](https://img.shields.io/badge/开发者指南-Base%20URL%20与接入检查-475569?style=flat-square&logo=readthedocs&logoColor=white)](https://lwy183178053.github.io/LwyLink/)
[![Visitors](https://visitor-badge.laobi.icu/badge?page_id=lwy183178053.LwyLink)](https://github.com/lwy183178053/LwyLink)

<p>
  <a href="https://lwylink.com"><b>🌐 立即注册使用</b></a>
  &nbsp;·&nbsp;
  <a href="https://lwylink.com/pricing"><b>📊 实时价目表与验真</b></a>
  &nbsp;·&nbsp;
  <a href="https://lwylink.com/leaderboard"><b>🏆 模型排行榜</b></a>
  &nbsp;·&nbsp;
  <a href="#quick-start"><b>⚡ 1 分钟接入</b></a>
  &nbsp;·&nbsp;
  <a href="#clients"><b>🔌 客户端配置</b></a>
</p>

</div>

---

## 🌟 核心优势

- **🧠 7 大主流厂商、8 条通道一站聚合**：当前上线 **24 个去重模型、28 条路由**，覆盖 **OpenAI（含生图）· Anthropic Claude（官方通道）· Google Gemini · DeepSeek · Zhipu GLM · Kimi · MiniMax**，一个账号统一按量计费。
- **💰 极低折扣，实时汇率透明对标**：提供免登录公开的[在线实时价目表](https://lwylink.com/pricing)，实时折算「本站价格 vs 官方原价」，支持 **人民币 / 美元 / 双币** 切换与缓存读写价透明展示，拒绝暗箱倍率。
- **🔍 公开模型验真 + 实时排行榜**：内置 **`lm-detector` 数字指纹验真** 与 **鹈鹕 SVG 实测展示**，并上线[在线模型排行榜](https://lwylink.com/leaderboard)（每 6 小时自动同步 **LMArena** 与 **Epoch AI ECI** 官方榜单，仅展示本站已上线模型）。
- **🔌 标准多协议兼容，一行代码迁移**：支持 OpenAI `Chat Completions`、`Responses` 与 Anthropic `Messages` 兼容接口，仅需修改 `base_url` 和 `api_key`，即可对接主流 SDK、Agent 框架与编程 IDE。
- **🛡️ 双域名热备，稳定低延迟**：主站 **`https://lwylink.com`** 与备用站 **`https://lwylink.xyz`** 同步运行，独立 API 端点 **`https://api.lwylink.com/v1`** / **`https://api.lwylink.xyz/v1`** 随时切换，支持流式输出（SSE）、Prompt Caching 与工具调用。

---

## 📊 当前上线通道与热门模型价格（每 1M Tokens）

> 下表为参考快照（参考汇率 `1 USD = 6.6916 CNY`），完整 **24 个模型 / 28 条路由**、缓存读写价、验真状态与实时汇率折算请查看：👉 **[https://lwylink.com/pricing](https://lwylink.com/pricing)**

| 厂商 | 通道分组 | 倍率 | 代表模型 | 本站输入 / 输出（人民币） | 官方原价参考（人民币） | 约合折扣 |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: |
| **OpenAI** | 普通 ChatGPT | `0.10×` | `gpt-6.3-astra` / `gpt-6.2-astra` | **¥0.80 / ¥4.00** | ¥53.53 / ¥267.66 | **约 0.15 折**（省 98.5%） |
| **OpenAI** | 普通 ChatGPT | `0.10×` | `gpt-6.2-sol` / `gpt-6.1-sol` | **¥0.20 / ¥1.00** | ¥13.38 / ¥66.92 | **约 0.15 折**（省 98.5%） |
| **OpenAI** | 稳定 ChatGPT | `0.15×` | `gpt-6.3-astra` / `gpt-6.2-astra` | **¥1.20 / ¥6.00** | ¥53.53 / ¥267.66 | **约 0.22 折**（省 97.8%） |
| **OpenAI** | 稳定 ChatGPT | `0.15×` | `gpt-6.2-sol` / `gpt-6.1-sol` | **¥0.30 / ¥1.50** | ¥13.38 / ¥66.92 | **约 0.22 折**（省 97.8%） |
| **OpenAI** | 稳定 ChatGPT | `0.15×` | `gpt-image-2.5` / `2.6-flare` / `2.6-sunburst` | **1K ¥0.06 · 2K ¥0.10 · 4K ¥0.14 / 张** | ¥0.40 ~ ¥0.94 / 张 | **约 1.5 折（按张）** |
| **Anthropic** | Claude（官方） | `1.70×` | `claude-fable-5-2` | **¥13.60 / ¥68.00** | ¥53.53 / ¥267.66 | **约 2.5 折**（省 74.6%） |
| **Anthropic** | Claude（官方） | `1.70×` | `claude-opus-5-6` | **¥6.80 / ¥34.00** | ¥26.77 / ¥133.83 | **约 2.5 折**（省 74.6%） |
| **Anthropic** | Claude（官方） | `1.70×` | `claude-sonnet-5-6` | **¥3.40 / ¥17.00** | ¥13.38 / ¥66.92 | **约 2.5 折**（省 74.6%） |
| **Anthropic** | Claude（官方） | `1.70×` | `claude-haiku-5-5` | **¥0.17 / ¥0.85** | ¥0.67 / ¥3.35 | **约 2.5 折**（省 74.6%） |
| **Google** | Gemini | `0.60×` | `gemini-4-carbon` | **¥2.40 / ¥12.00** | ¥26.77 / ¥133.83 | **约 0.90 折**（省 91.0%） |
| **Google** | Gemini | `0.60×` | `gemini-4-neon` | **¥1.80 / ¥9.00** | ¥20.07 / ¥100.37 | **约 0.90 折**（省 91.0%） |
| **Google** | Gemini | `0.60×` | `gemini-4-helium` | **¥0.90 / ¥4.50** | ¥10.04 / ¥50.19 | **约 0.90 折**（省 91.0%） |
| **DeepSeek** | DeepSeek | `0.20×` | `deepseek-v4-pro` | **¥1.77 / ¥5.30** | ¥8.83 / ¥26.50 | **2.0 折**（省 80.0%） |
| **DeepSeek** | DeepSeek | `0.20×` | `deepseek-v4.1-flash`（含 `1017` / `1214`） | **¥0.40 / ¥1.61** | ¥2.01 / ¥8.03 | **2.0 折**（省 80.0%） |
| **Zhipu GLM** | GLM | `0.20×` | `glm-5.4` | **¥1.60 / ¥5.60** | ¥8.00 / ¥28.00 | **2.0 折**（省 80.0%） |
| **Zhipu GLM** | GLM | `0.20×` | `glm-5.3-flash` | **¥0.16 / ¥0.56** | ¥0.80 / ¥2.80 | **2.0 折**（省 80.0%） |
| **Kimi** | Kimi | `0.23×` | `kimi-k3.1-pro` | **¥2.99 / ¥15.64** | ¥13.00 / ¥68.00 | **2.3 折**（省 77.0%） |
| **Kimi** | Kimi | `0.23×` | `kimi-k3.2-flash` | **¥0.46 / ¥1.84** | ¥2.00 / ¥8.00 | **2.3 折**（省 77.0%） |
| **MiniMax** | MiniMax | `0.20×` | `minimax-m4` | **¥1.00 / ¥4.00** | ¥5.00 / ¥20.00 | **2.0 折**（省 80.0%） |
| **MiniMax** | MiniMax | `0.20×` | `minimax-m3.1-flash` | **¥0.20 / ¥0.80** | ¥1.00 / ¥4.00 | **2.0 折**（省 80.0%） |

*注：实际计费、汇率变动、上下文窗口及最新模型增删请以 [lwylink.com/pricing](https://lwylink.com/pricing) 实时展示为准；按模型能力选型可参考 [lwylink.com/leaderboard](https://lwylink.com/leaderboard)。*

---

<a id="quick-start"></a>

## ⚡ 快速开始 (Quick Start)

1. 前往官网 **[https://lwylink.com](https://lwylink.com)**（备用域名 **[https://lwylink.xyz](https://lwylink.xyz)**）注册账号并在控制台生成 `API Key`（`sk-...`）。
2. 将客户端或代码中的接口地址设置为：
   ```text
   主 API 端点: https://api.lwylink.com/v1
   备用 API 端点: https://api.lwylink.xyz/v1
   ```
   *(也兼容通过站点域名 `https://lwylink.com/v1` 访问。)*

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    api_key="sk-替换为你的LwyLink密钥",
    base_url="https://api.lwylink.com/v1",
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
  baseURL: "https://api.lwylink.com/v1",
});

const completion = await client.chat.completions.create({
  model: "deepseek-v4-pro",
  messages: [{ role: "user", content: "你好，请介绍一下你自己。" }],
});

console.log(completion.choices[0].message.content);
```

### cURL

```bash
curl https://api.lwylink.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-替换为你的LwyLink密钥" \
  -d '{
    "model": "gemini-4-carbon",
    "messages": [{"role": "user", "content": "Hello, LwyLink!"}]
  }'
```

---

<a id="clients"></a>

## 🔌 主流 AI 编程工具与客户端配置

只要支持 **OpenAI Compatible API**（或 Anthropic `Messages` 接口）的客户端均可开箱即用：

| 工具 / 客户端 | 推荐配置方式 |
| :--- | :--- |
| **Codex CLI / OpenAI 兼容 CLI** | 设置 `OPENAI_BASE_URL=https://api.lwylink.com/v1` 与 `OPENAI_API_KEY=sk-...` |
| **Claude Code / Anthropic 兼容客户端** | 设置 Anthropic Base URL 为 `https://api.lwylink.com` 与 Claude 分组 `API Key` |
| **Cline / Roo Code / Continue** | API Provider 选 `OpenAI Compatible`，Base URL 填 `https://api.lwylink.com/v1`，填入 Key 与模型名 |
| **Cursor** | 在 Settings → Models 中开启 `Override OpenAI Base URL`，填入 `https://api.lwylink.com/v1` |
| **Cherry Studio / ChatBox** | 添加自定义 OpenAI 服务商，API 地址填 `https://api.lwylink.com/v1`，可一键拉取模型列表 |
| **LobeChat / NextChat / Open WebUI** | 填入接口地址 `https://api.lwylink.com/v1` 及 API Key 即可直接对话与调用工具 |

---

## ❓ 常见问题 (FAQ)

<details>
<summary><b>1. 「普通 ChatGPT (0.10×)」和「稳定 ChatGPT (0.15×)」有什么区别？</b></summary>

- **普通通道（0.10×）**：极致性价比，适合日常对话、轻中度开发与脚本测试。
- **稳定通道（0.15×）**：更高稳定性与更全模型覆盖（包含 `gpt-image-2.5 / 2.6` 多模态绘图模型），适合重度 AI 编程、长时间 Agent 工作流与生产环境调用。
</details>

<details>
<summary><b>2. Claude 分组倍率为什么是 `1.70×`？</b></summary>

Claude 分组接入官方正品 Anthropic API 通道（`claude-opus-5-6` / `claude-sonnet-5-6` / `claude-haiku-5-5` / `claude-fable-5-2`），并已在价目表公开 **`lm-detector` 数字指纹验真** 与 **SVG 实测** 结果，按站点美元计费倍率折算后约合官方原价 **2.5 折**，适合对原生能力与真实性要求高的场景。
</details>

<details>
<summary><b>3. 「模型排行榜」的数据来源是什么？</b></summary>

[https://lwylink.com/leaderboard](https://lwylink.com/leaderboard) 每 6 小时自动同步开源权威榜单 **`lmarena-ai/leaderboard-dataset`（Chatbot Arena）** 与 **`Epoch AI ECI`** 公开数据，并仅筛选展示本站当前已上线的模型，方便结合价格表直接选型。
</details>

<details>
<summary><b>4. 为什么调用返回 401 / 404？</b></summary>

- `401`：请检查 API Key 是否完整复制、账号余额是否充足，以及 Key 对应的分组权限是否包含当前模型。
- `404`：请检查 `Base URL` 是否多了或少了 `/v1`（部分客户端会自动拼接 `/v1`，此时只需填写 `https://api.lwylink.com`），以及模型名称是否与 [价目表](https://lwylink.com/pricing) 完全一致。
</details>

<details>
<summary><b>5. 主域名偶尔连不上怎么办？</b></summary>

可将官网或接口域名切换至热备域名：主站 `https://lwylink.xyz`，API 端点 `https://api.lwylink.xyz/v1`，账号、余额与 API Key 完全互通。
</details>

---

## 🤝 交流与入口导航

- **官网控制台**：[https://lwylink.com](https://lwylink.com)（热备：[https://lwylink.xyz](https://lwylink.xyz)）
- **实时价目表与验真**：[https://lwylink.com/pricing](https://lwylink.com/pricing)
- **模型排行榜**：[https://lwylink.com/leaderboard](https://lwylink.com/leaderboard)
- **开发者接入指南**：[https://lwy183178053.github.io/LwyLink/](https://lwy183178053.github.io/LwyLink/)
- **问题反馈 / 新模型需求 / 合作交流**：欢迎在本仓库提交 **[GitHub Issue](https://github.com/lwy183178053/LwyLink/issues)**。

---

<div align="center">

如果 **LwyLink** 帮你省下了可观的 Token 费用，欢迎点个 **⭐ Star** 支持一下！

</div>
