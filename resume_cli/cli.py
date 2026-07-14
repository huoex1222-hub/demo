import json
import os
import click

from .pdf_parser import parse_pdf, PDFParserError
from .ai_client import AIClient, AIClientError
from .errors import FileError
from .config import is_api_key_set


@click.group()
@click.version_option(version="0.1.0")
def main():
    """AI Resume Parser CLI Tool - 简历解析与匹配评分工具"""
    pass


@main.command("parse")
@click.argument("pdf_path", type=click.Path(exists=False))
@click.option("--output", "-o", type=click.Path(), help="输出文件路径")
def parse_command(pdf_path: str, output: str = None):
    """解析PDF简历，提取文本内容"""
    try:
        text = parse_pdf(pdf_path)
        if output:
            with open(output, "w", encoding="utf-8") as f:
                f.write(text)
            click.echo(f"文本内容已保存到: {output}")
        else:
            click.echo(text)
    except PDFParserError as e:
        click.echo(f"错误: {e}", err=True)
        raise click.Abort()


@main.command("extract")
@click.argument("pdf_path", type=click.Path(exists=False))
@click.option("--output", "-o", type=click.Path(), help="输出文件路径")
@click.option("--mock", is_flag=True, help="使用Mock模式，不调用真实AI API")
def extract_command(pdf_path: str, output: str = None, mock: bool = False):
    """调用AI提取简历结构化信息"""
    try:
        resume_text = parse_pdf(pdf_path)
        client = AIClient(mock=mock)

        if not mock and not is_api_key_set():
            click.echo("警告: OPENAI_API_KEY 未配置，将使用Mock模式", err=True)
            client = AIClient(mock=True)

        result = client.extract_resume_info(resume_text)

        json_output = json.dumps(result, ensure_ascii=False, indent=2)

        if output:
            with open(output, "w", encoding="utf-8") as f:
                f.write(json_output)
            click.echo(f"提取结果已保存到: {output}")
        else:
            click.echo(json_output)

    except PDFParserError as e:
        click.echo(f"PDF解析错误: {e}", err=True)
        raise click.Abort()
    except AIClientError as e:
        click.echo(f"AI调用错误: {e}", err=True)
        raise click.Abort()


@main.command("score")
@click.argument("pdf_path", type=click.Path(exists=False))
@click.option("--jd", required=True, type=click.Path(exists=False), help="岗位描述文件路径")
@click.option("--output", "-o", type=click.Path(), help="输出文件路径")
@click.option("--mock", is_flag=True, help="使用Mock模式，不调用真实AI API")
def score_command(pdf_path: str, jd: str, output: str = None, mock: bool = False):
    """根据JD对简历进行匹配评分"""
    try:
        resume_text = parse_pdf(pdf_path)

        if not os.path.exists(jd):
            raise FileError(f"JD文件不存在: {jd}")

        with open(jd, "r", encoding="utf-8") as f:
            jd_text = f.read().strip()

        if not jd_text:
            raise FileError("JD文件内容为空")

        client = AIClient(mock=mock)

        if not mock and not is_api_key_set():
            click.echo("警告: OPENAI_API_KEY 未配置，将使用Mock模式", err=True)
            client = AIClient(mock=True)

        result = client.score_resume(resume_text, jd_text)

        json_output = json.dumps(result, ensure_ascii=False, indent=2)

        if output:
            with open(output, "w", encoding="utf-8") as f:
                f.write(json_output)
            click.echo(f"评分结果已保存到: {output}")
        else:
            click.echo(json_output)

    except PDFParserError as e:
        click.echo(f"PDF解析错误: {e}", err=True)
        raise click.Abort()
    except FileError as e:
        click.echo(f"文件错误: {e}", err=True)
        raise click.Abort()
    except AIClientError as e:
        click.echo(f"AI调用错误: {e}", err=True)
        raise click.Abort()


if __name__ == "__main__":
    main()
