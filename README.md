# GitHub Trending + Bark

抓取 GitHub Trending 热门项目，通过 LLM 生成中文摘要，上传到 Cloudflare R2，再通过 Bark 推送到 iPhone。

## 工作流程

```
抓取 GitHub Trending → LLM 生成中文摘要 → 上传 HTML 到 Cloudflare R2 → Bark 推送通知（含链接）
```

## 项目结构

```
├── config.py             # 加载 .env 配置
├── github_trending.py    # 抓取 GitHub Trending 页面
├── summarizer.py         # 调用 LLM 生成中文 HTML 摘要
├── r2_publisher.py       # 上传 HTML 到 Cloudflare R2
├── bark_notifier.py      # 通过 Bark 发送推送通知
├── main.py               # 入口文件
├── requirements.txt      # Python 依赖
├── Dockerfile            # Docker 镜像
└── .env.example          # 配置模板
```

## 配置说明

| 变量 | 必填 | 说明 |
|---|---|---|
| `LLM_BASE_URL` | 是 | OpenAI 兼容的 API 地址 |
| `LLM_API_KEY` | 是 | LLM API Key |
| `LLM_MODEL` | 否 | 模型名称 |
| `R2_ACCOUNT_ID` | 是 | Cloudflare Account ID |
| `R2_ACCESS_KEY_ID` | 是 | R2 API 令牌 Access Key ID |
| `R2_SECRET_ACCESS_KEY` | 是 | R2 API 令牌 Secret Access Key |
| `R2_BUCKET` | 是 | R2 Bucket 名称 |
| `R2_CUSTOM_DOMAIN` | 是 | R2 绑定的自定义域名（如 `https://git.yourdomain.com`） |
| `BARK_KEY` | 是 | Bark 推送 Key |
| `TRENDING_SINCE` | 否 | 趋势范围：`daily`、`weekly`、`monthly`，默认 `daily` |
| `TRENDING_COUNT` | 否 | 获取仓库数量，默认 `15` |

LLM 支持任何 OpenAI 格式的 API，包括 OpenAI、SiliconFlow、DeepSeek、Groq、本地 Ollama 等。

### 获取 R2 API 令牌

1. 登录 [Cloudflare Dashboard](https://dash.cloudflare.com)
2. 左侧菜单点击 **R2 对象存储**
3. 右上角点击 **管理 R2 API 令牌** → **创建 API 令牌**
4. 权限选择 **对象读和写**
5. 创建后复制 Access Key ID 和 Secret Access Key

### 获取 Bark Key

打开 iPhone 上的 Bark APP，首页显示的推送 URL 中 `https://api.day.app/` 后面的部分即为 Key。

## 本地运行

```bash
# 1. 安装依赖
conda activate bug
pip install -r requirements.txt

# 2. 配置
cp .env.example .env
# 编辑 .env 填入配置

# 3. 运行
python main.py
```

## Docker 部署

```bash
# 构建
docker build -t bark-tredings .

# 运行
docker run --rm --env-file .env bark-tredings
```

## 部署到 Ubuntu 服务器

### 1. 克隆项目

```bash
git clone https://github.com/iqiang111/BarkTredings.git /opt/bark-tredings
```

### 2. 初始化环境

```bash
cd /opt/bark-tredings
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. 配置

```bash
cp .env.example .env
nano .env
```

### 4. 测试运行

```bash
cd /opt/bark-tredings && .venv/bin/python main.py
```

### 5. 定时任务（每 3 天执行一次）

```bash
crontab -e
```

```cron
0 8 */3 * * cd /opt/bark-tredings && .venv/bin/python main.py >> /opt/bark-tredings/cron.log 2>&1
```

Docker 方式：

```cron
0 8 */3 * * docker run --rm --env-file /opt/bark-tredings/.env bark-tredings >> /opt/bark-tredings/cron.log 2>&1
```
