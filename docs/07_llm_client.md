# 第 7 课：接入可切换的大模型 API

这一课把占位回复换成真实大模型。

你现在用的是智谱 API，但我们不把代码写死成“只能智谱”。项目改成一组通用配置：

```text
LLM_PROVIDER
LLM_API_KEY
LLM_BASE_URL
LLM_MODEL
```

只要服务兼容 OpenAI 的 `/chat/completions` 格式，就可以接入。

## 智谱配置

在 `.env` 里这样填：

```text
LLM_PROVIDER=zhipu
LLM_API_KEY=你的智谱API Key
LLM_BASE_URL=https://open.bigmodel.cn/api/paas/v4
LLM_MODEL=glm-4-flash
```

如果你之后换其他模型，只需要换这几行。

## 千问示例

```text
LLM_PROVIDER=qwen
LLM_API_KEY=你的千问API Key
LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
LLM_MODEL=qwen-plus
```

## 关键代码

文件：`app/llm_client.py`

```python
payload = {
    "model": settings.llm_model,
    "messages": [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ],
}
```

请求地址会拼成：

```text
{LLM_BASE_URL}/chat/completions
```

## 自测

```powershell
python scripts/check_llm.py
```

如果没填 key，会看到：

```text
LLM disabled: LLM_API_KEY is empty or still a placeholder in .env
```

如果填了 key，会看到模型返回的一句话。
