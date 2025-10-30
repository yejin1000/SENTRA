from typing import Tuple
import os
import openai
import logging

logger = logging.getLogger(__name__)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
openai.api_key = OPENAI_API_KEY

def heuristic_classify(message: str) -> Tuple[str, str]:
    # 간단한 휴리스틱 분류 예시
    category = "general"
    priority = "medium"
    if "urgent" in message.lower():
        priority = "high"
    elif "low" in message.lower():
        priority = "low"
    if "bug" in message.lower():
        category = "bug"
    elif "feature" in message.lower():
        category = "feature"
    logger.info(f"Heuristic classify category={category}, priority={priority}")
    return category, priority

def openai_classify(message: str) -> Tuple[str, str]:
    if not OPENAI_API_KEY:
        logger.warning("OpenAI API key not set, fallback to heuristic")
        return heuristic_classify(message)
    try:
        prompt = f"Classify this message into category and priority:\nMessage: {message}\nRespond in JSON with 'category' and 'priority'"
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "system", "content": "You are an intelligent classifier."},
                      {"role": "user", "content": prompt}],
            max_tokens=50
        )
        content = response.choices[0].message.content.strip()
        import json
        data = json.loads(content)
        category = data.get("category", "general")
        priority = data.get("priority", "medium")
        logger.info(f"OpenAI classify category={category}, priority={priority}")
        return category, priority
    except Exception as e:
        logger.error(f"OpenAI classification failed: {e}")
        return heuristic_classify(message)

def classify_message(message: str) -> Tuple[str, str]:
    # OpenAI API 키가 있으면 AI 분류, 아니면 휴리스틱으로
    if OPENAI_API_KEY:
        return openai_classify(message)
    return heuristic_classify(message)
