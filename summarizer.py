from openai import OpenAI, APIError

from config import LLM_BASE_URL, LLM_API_KEY, LLM_MODEL

SYSTEM_PROMPT = """\
你是一位简洁的技术资讯作者。你将收到一份 GitHub 热门仓库列表，请用中文撰写一份\
有吸引力的每日摘要，输出格式为 HTML。

规则：
- 用 1-2 句话概括今天的整体趋势。
- 对每个仓库写一小段（2-3 句），说明它的功能和亮点。仓库名称用可点击的链接。
- 如果存在自然的分组（如 AI/ML、开发工具、Web 等），按主题分类，用 <h3> 标签。
- 仅使用以下 HTML 标签：<h3>、<p>、<a>、<strong>、<em>、<ul>、<li>。
- 不要包含 <html>、<head>、<body>、<style> 或 <h1> 标签，只输出内容片段。
- 总字数控制在 1500 字以内。\
"""

client = OpenAI(base_url=LLM_BASE_URL, api_key=LLM_API_KEY, timeout=120)


def summarize(repos: list[dict]) -> str:
    lines = ["Here are today's trending GitHub repositories:\n"]
    for i, r in enumerate(repos, 1):
        lines.append(
            f"{i}. {r['name']} - ⭐ {r['stars']} - {r['language']}\n"
            f"   Description: {r['description']}\n"
            f"   Trending: {r['stars_delta']}\n"
            f"   URL: {r['url']}\n"
        )
    user_msg = "\n".join(lines)

    try:
        response = client.chat.completions.create(
            model=LLM_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_msg},
            ],
            temperature=0.7,
        )
    except APIError as e:
        raise RuntimeError(
            f"LLM API call failed [{e.status_code}]: {e.message}\n"
            f"  base_url: {LLM_BASE_URL}\n"
            f"  model:    {LLM_MODEL}\n"
            f"  Please check your LLM_BASE_URL, LLM_API_KEY, and LLM_MODEL in .env"
        ) from e
    return response.choices[0].message.content
