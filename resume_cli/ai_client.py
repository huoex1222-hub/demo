import json
import re
import requests
from typing import Dict, Any, List

from .config import OPENAI_API_KEY, OPENAI_API_BASE, OPENAI_MODEL
from .errors import AIClientError


class AIClient:
    def __init__(self, mock: bool = False):
        self.mock = mock

    def call_api(self, prompt: str) -> str:
        if self.mock:
            return self._mock_response(prompt)

        if not OPENAI_API_KEY:
            raise AIClientError("OPENAI_API_KEY 未配置，请设置环境变量")

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {OPENAI_API_KEY}"
        }

        data = {
            "model": OPENAI_MODEL,
            "messages": [
                {"role": "system", "content": "你是一个专业的简历分析助手。请严格按照JSON格式返回结果，不要包含任何Markdown格式或额外说明。"},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.1
        }

        try:
            response = requests.post(
                f"{OPENAI_API_BASE}/chat/completions",
                headers=headers,
                json=data,
                timeout=60
            )
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            raise AIClientError(f"API调用失败: {str(e)}")

        try:
            result = response.json()
            return result["choices"][0]["message"]["content"]
        except (KeyError, IndexError) as e:
            raise AIClientError(f"API响应格式错误: {str(e)}")

    def _mock_response(self, prompt: str) -> str:
        if "提取" in prompt or "extract" in prompt.lower():
            return json.dumps({
                "name": "张三",
                "phone": "13812345678",
                "email": "zhangsan@example.com",
                "city": "北京",
                "education": [
                    {
                        "school": "北京大学",
                        "major": "计算机科学与技术",
                        "degree": "硕士",
                        "graduation_time": "2023年6月"
                    }
                ],
                "skills": ["Python", "Java", "React", "MySQL", "Docker"]
            }, ensure_ascii=False, indent=2)
        elif "评分" in prompt or "score" in prompt.lower():
            return json.dumps({
                "overall_score": 82,
                "skill_score": 88,
                "experience_score": 80,
                "education_score": 75,
                "comment": "候选人具备较好的全栈开发基础，技能与岗位要求较匹配，但缺少明确的大模型应用经验。",
                "interview_questions": [
                    "请介绍一个你主导过的全栈项目。",
                    "你是否有调用大模型API的实际经验？"
                ]
            }, ensure_ascii=False, indent=2)
        return json.dumps({"message": "mock response"}, ensure_ascii=False)

    def parse_json_response(self, response_text: str) -> Dict[str, Any]:
        try:
            json_match = re.search(r"\{[\s\S]*\}", response_text)
            if json_match:
                json_str = json_match.group(0)
                return json.loads(json_str)
            return json.loads(response_text)
        except json.JSONDecodeError as e:
            raise AIClientError(f"JSON解析失败: {str(e)}")

    def extract_resume_info(self, resume_text: str) -> Dict[str, Any]:
        prompt = f"""请从以下简历文本中提取结构化信息，严格按照JSON格式返回，不要包含任何额外说明。

需要提取的字段：
- name: 姓名
- phone: 电话
- email: 邮箱
- city: 所在城市
- education: 教育经历数组，每个元素包含 school(学校), major(专业), degree(学历), graduation_time(毕业时间)
- skills: 技能列表

简历文本：
{resume_text}

请只返回JSON格式结果。"""

        response = self.call_api(prompt)
        data = self.parse_json_response(response)
        self._validate_extract_result(data)
        return data

    def score_resume(self, resume_text: str, jd_text: str) -> Dict[str, Any]:
        prompt = f"""请根据以下岗位描述（JD）对简历进行匹配评分，严格按照JSON格式返回，不要包含任何额外说明。

评分标准：
- overall_score: 综合评分(0-100)
- skill_score: 技能匹配度(0-100)
- experience_score: 经验匹配度(0-100)
- education_score: 学历匹配度(0-100)
- comment: 简要评价和匹配理由
- interview_questions: 面试问题列表（3-5个）

岗位描述（JD）：
{jd_text}

简历文本：
{resume_text}

请只返回JSON格式结果。"""

        response = self.call_api(prompt)
        data = self.parse_json_response(response)
        self._validate_score_result(data)
        return data

    def _validate_extract_result(self, data: Dict[str, Any]):
        required_fields = ["name", "phone", "email", "city", "education", "skills"]
        for field in required_fields:
            if field not in data:
                raise AIClientError(f"缺少必填字段: {field}")

        if not isinstance(data["education"], list):
            raise AIClientError("education 必须是数组")

        if not isinstance(data["skills"], list):
            raise AIClientError("skills 必须是数组")

    def _validate_score_result(self, data: Dict[str, Any]):
        required_fields = ["overall_score", "skill_score", "experience_score", "education_score", "comment", "interview_questions"]
        for field in required_fields:
            if field not in data:
                raise AIClientError(f"缺少必填字段: {field}")

        score_fields = ["overall_score", "skill_score", "experience_score", "education_score"]
        for field in score_fields:
            value = data[field]
            if not isinstance(value, int) or value < 0 or value > 100:
                raise AIClientError(f"{field} 必须是0-100之间的整数")

        if not isinstance(data["interview_questions"], list):
            raise AIClientError("interview_questions 必须是数组")
