# AI Resume Parser CLI

AI 简历解析 CLI 工具，支持读取 PDF 简历，调用 AI 模型提取关键信息，并根据岗位描述进行匹配评分。

## 技术选型

- **编程语言**: Python 3.8+
- **CLI框架**: Click
- **PDF解析**: PyPDF2
- **AI模型**: OpenAI API (GPT-3.5/GPT-4)
- **测试框架**: pytest

## 环境变量配置

复制 `.env.example` 文件为 `.env`，并配置 OpenAI API Key：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```bash
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_API_BASE=https://api.openai.com/v1
OPENAI_MODEL=gpt-3.5-turbo
```

## 安装方式

### 使用 pip 安装

```bash
pip install -r requirements.txt
pip install -e .
```

### 使用虚拟环境（推荐）

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

pip install -r requirements.txt
pip install -e .
```

## CLI 命令说明

### 1. 解析 PDF 简历

提取 PDF 简历中的文本内容：

```bash
resume-cli parse ./resume.pdf
```

保存到文件：

```bash
resume-cli parse ./resume.pdf --output resume.txt
```

### 2. 提取结构化信息

调用 AI 模型从简历中提取结构化信息：

```bash
resume-cli extract ./resume.pdf
```

保存结果到文件：

```bash
resume-cli extract ./resume.pdf --output result.json
```

使用 Mock 模式（无需 API Key）：

```bash
resume-cli extract ./resume.pdf --mock
```

输出格式：

```json
{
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
}
```

### 3. 简历匹配评分

根据岗位描述对简历进行匹配评分：

```bash
resume-cli score ./resume.pdf --jd ./jd.txt
```

保存结果到文件：

```bash
resume-cli score ./resume.pdf --jd ./jd.txt --output score.json
```

使用 Mock 模式：

```bash
resume-cli score ./resume.pdf --jd ./jd.txt --mock
```

输出格式：

```json
{
  "overall_score": 82,
  "skill_score": 88,
  "experience_score": 80,
  "education_score": 75,
  "comment": "候选人具备较好的全栈开发基础，技能与岗位要求较匹配，但缺少明确的大模型应用经验。",
  "interview_questions": [
    "请介绍一个你主导过的全栈项目。",
    "你是否有调用大模型API的实际经验？"
  ]
}
```

### 4. 帮助信息

```bash
resume-cli --help
resume-cli parse --help
resume-cli extract --help
resume-cli score --help
```

## 示例输入和输出

### 示例 JD 文件

参见 `examples/jd.txt`

### Mock 模式输出示例

**extract 命令：**

```json
{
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
}
```

**score 命令：**

```json
{
  "overall_score": 82,
  "skill_score": 88,
  "experience_score": 80,
  "education_score": 75,
  "comment": "候选人具备较好的全栈开发基础，技能与岗位要求较匹配，但缺少明确的大模型应用经验。",
  "interview_questions": [
    "请介绍一个你主导过的全栈项目。",
    "你是否有调用大模型API的实际经验？"
  ]
}
```

## 已实现功能

- ✅ PDF 文本解析（支持异常处理）
- ✅ AI 结构化信息提取（JSON格式）
- ✅ JD 匹配评分（0-100分）
- ✅ Mock 模式（无需 API Key 即可演示）
- ✅ 结果保存到文件 (`--output`)
- ✅ 基础错误处理
- ✅ 单元测试

## 项目结构

```
resume-cli/
├── resume_cli/
│   ├── __init__.py
│   ├── ai_client.py      # AI API 客户端
│   ├── cli.py            # CLI 命令定义
│   ├── config.py         # 配置管理
│   └── pdf_parser.py     # PDF 解析模块
├── tests/
│   ├── test_ai_client.py # AI 客户端测试
│   └── test_pdf_parser.py # PDF 解析测试
├── examples/
│   └── jd.txt            # 示例 JD 文件
├── .env.example          # 环境变量示例
├── requirements.txt      # 依赖列表
├── pyproject.toml        # 项目配置
└── README.md             # 项目文档
```

## 运行测试

```bash
pytest tests/ -v
```

## 已知问题或未完成内容

- 暂不支持扫描件 PDF 的 OCR 识别
- 暂不支持自定义 AI 模型参数
- 暂未实现详细日志输出
- 暂未提供 Dockerfile

## License

MIT License
