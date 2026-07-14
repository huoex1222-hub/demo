import pytest
from resume_cli.ai_client import AIClient
from resume_cli.errors import AIClientError


def test_mock_extract():
    client = AIClient(mock=True)
    result = client.extract_resume_info("这是一份测试简历")
    
    assert "name" in result
    assert "phone" in result
    assert "email" in result
    assert "city" in result
    assert "education" in result
    assert "skills" in result
    assert isinstance(result["education"], list)
    assert isinstance(result["skills"], list)


def test_mock_score():
    client = AIClient(mock=True)
    result = client.score_resume("这是一份测试简历", "这是一份测试JD")
    
    assert "overall_score" in result
    assert "skill_score" in result
    assert "experience_score" in result
    assert "education_score" in result
    assert "comment" in result
    assert "interview_questions" in result
    
    assert 0 <= result["overall_score"] <= 100
    assert 0 <= result["skill_score"] <= 100
    assert 0 <= result["experience_score"] <= 100
    assert 0 <= result["education_score"] <= 100
    assert isinstance(result["interview_questions"], list)


def test_json_parsing_with_markdown():
    client = AIClient(mock=True)
    markdown_response = """```json
{"name": "张三", "phone": "13800000000"}
```"""
    result = client.parse_json_response(markdown_response)
    assert result["name"] == "张三"
    assert result["phone"] == "13800000000"


def test_validate_extract_result_missing_field():
    client = AIClient(mock=True)
    data = {"name": "张三", "phone": "13800000000"}
    with pytest.raises(AIClientError, match="缺少必填字段"):
        client._validate_extract_result(data)


def test_validate_score_result_invalid_score():
    client = AIClient(mock=True)
    data = {
        "overall_score": 150,
        "skill_score": 80,
        "experience_score": 80,
        "education_score": 75,
        "comment": "测试",
        "interview_questions": ["问题1"]
    }
    with pytest.raises(AIClientError, match="必须是0-100之间的整数"):
        client._validate_score_result(data)
