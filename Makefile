.PHONY: install test clean build run-mock-demo

install:
	pip install -r requirements.txt
	pip install -e .

test:
	pytest tests/ -v

clean:
	rm -rf dist build *.egg-info __pycache__ .pytest_cache

build:
	python -m build

run-mock-demo:
	python -m resume_cli.cli extract --mock examples/resume.pdf || echo "示例PDF不存在，使用模拟文本演示"
	python -m resume_cli.cli score --mock examples/resume.pdf --jd examples/jd.txt || echo "示例文件不存在，使用模拟文本演示"
