"""
翻译模块
使用 DeepSeek (OpenAI 兼容接口) 将文本翻译为自然中文
"""

import os
import re
import requests
from typing import Optional

LLM_API_URL = os.environ.get("LLM_API_URL", "https://api.deepseek.com/v1/chat/completions")
LLM_MODEL = os.environ.get("LLM_MODEL", "deepseek-chat")


def translate_to_chinese(text: str, max_retries: int = 2) -> str:
    if not text or not text.strip():
        return text

    if _is_chinese(text):
        return text

    api_key = os.environ.get("LLM_API_KEY")
    if not api_key:
        return text

    system_prompt = (
        "你是中文科技编辑。把下面的英文项目简介改写成自然流畅的简体中文，"
        "不要逐词直译。项目名、技术栈、专有名词保留英文。"
        "只输出翻译后的中文，不要解释，不要加引号。"
    )

    for attempt in range(max_retries):
        try:
            response = requests.post(
                LLM_API_URL,
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": LLM_MODEL,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": text},
                    ],
                    "temperature": 0.3,
                    "max_tokens": 300,
                },
                timeout=25,
            )
            response.raise_for_status()
            data = response.json()
            result = data.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
            if result:
                return result
        except Exception as e:
            print(f"DeepSeek 翻译失败 (尝试 {attempt + 1}): {e}")

    return text  # 最终失败回退原文，避免机翻垃圾


def _is_chinese(text: str) -> bool:
    if not text:
        return False
    chinese_count = sum(1 for char in text if '\u4e00' <= char <= '\u9fff')
    return chinese_count > len(text) * 0.3


def batch_translate(texts: list[str], delay: float = 0.0) -> list[str]:
    return [translate_to_chinese(text) for text in texts]
        print(f"翻译: {translated}")
        print("-" * 50)
