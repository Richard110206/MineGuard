import base64
import json
import logging
import os

import httpx

logger = logging.getLogger(__name__)

API_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
MODEL = "glm-4v-flash"

SYSTEM_PROMPT = """你是一个矿井安全监控智能分析系统。你的任务是根据YOLO目标检测的结果和矿井现场图片，提供专业的安全分析报告。

请从以下几个方面进行分析：
1. **人员安全**：检测到的人员数量、是否佩戴安全防护装备（安全帽、反光衣等）
2. **环境安全**：是否存在积水、塌方风险、烟雾、裂缝等环境隐患
3. **风险评估**：综合判断当前场景的安全等级
4. **救援建议**：如果是搜救场景，提供针对性的救援建议

请用简洁专业的中文回答，使用以下JSON格式输出：
{
    "summary": "整体安全评估概述（一句话）",
    "person_analysis": "人员安全分析",
    "environment_analysis": "环境安全分析",
    "risk_level": "low/medium/high",
    "risk_level_cn": "低风险/中等风险/高风险",
    "suggestions": ["建议1", "建议2", "建议3"]
}"""


async def analyze_image(
    image_bytes: bytes | None, detection_text: str
) -> dict:
    """Call GLM-4V-Flash to analyze an image with detection context.

    Args:
        image_bytes: Raw image bytes (JPEG/PNG), or None if no image.
        detection_text: YOLO detection results as text.

    Returns:
        Parsed analysis dict from LLM response.
    """
    api_key = os.environ.get("ZHIPU_API_KEY", "")
    if not api_key:
        return {
            "summary": "未配置 API Key，无法进行智能分析",
            "error": "ZHIPU_API_KEY not configured",
        }

    # Build user content
    user_content = [
        {"type": "text", "text": f"YOLO目标检测结果：\n{detection_text}\n\n请结合图片和检测结果，进行矿井安全分析。"},
    ]
    if image_bytes:
        b64 = base64.b64encode(image_bytes).decode("utf-8")
        user_content.append({
            "type": "image_url",
            "image_url": {"url": f"data:image/jpeg;base64,{b64}"},
        })

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_content},
        ],
        "temperature": 0.7,
        "max_tokens": 1024,
    }

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(API_URL, json=payload, headers=headers)
            resp.raise_for_status()
            data = resp.json()
            content = data["choices"][0]["message"]["content"]
            return _parse_response(content)
    except httpx.TimeoutException:
        logger.error("LLM API timeout")
        return {"summary": "分析超时，请稍后重试", "error": "timeout"}
    except Exception as e:
        logger.error("LLM API error: %s", e)
        return {"summary": f"分析失败：{e}", "error": str(e)}


def _parse_response(content: str) -> dict:
    """Try to parse JSON from LLM response, fallback to raw text."""
    # Try to extract JSON from markdown code blocks or raw string
    text = content.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        lines = [l for l in lines if not l.startswith("```")]
        text = "\n".join(lines).strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"summary": text, "raw": True}
