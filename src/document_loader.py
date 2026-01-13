import os
from typing import List, Optional
import PyPDF2


def load_pdf(file_path: str) -> str:
    """
    加载PDF文档并提取文本

    Args:
        file_path: PDF文件路径

    Returns:
        提取的文本内容
    """
    try:
        print(f"📖 正在解析PDF: {file_path}")

        with open(file_path, 'rb') as file:
            # 创建PDF阅读器
            pdf_reader = PyPDF2.PdfReader(file)

            # 获取总页数
            total_pages = len(pdf_reader.pages)
            print(f"  文档页数: {total_pages}")

            # 逐页提取文本
            text_content = []
            for page_num in range(total_pages):
                page = pdf_reader.pages[page_num]
                text = page.extract_text()
                if text.strip():  # 跳过空页
                    text_content.append(text)

            # 合并所有文本
            full_text = "\n".join(text_content)

            print(f"✅ 成功解析，提取文本长度: {len(full_text)} 字符")
            return full_text

    except Exception as e:
        print(f"❌ PDF解析失败: {str(e)}")
        return ""


def load_txt(file_path: str) -> str:
    """加载TXT文档"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        print(f"✅ 加载TXT文档: {file_path}, 长度: {len(content)}")
        return content
    except Exception as e:
        print(f"❌ TXT加载失败: {str(e)}")
        return ""


def load_documents(folder_path: str) -> List[str]:
    """
    加载文件夹中的所有文档

    Args:
        folder_path: 文档文件夹路径

    Returns:
        文档内容列表
    """
    documents = []

    if not os.path.exists(folder_path):
        print(f"⚠️  文件夹不存在: {folder_path}")
        return documents

    # 遍历文件夹
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # 根据扩展名选择加载方式
        if filename.lower().endswith('.pdf'):
            content = load_pdf(file_path)
        elif filename.lower().endswith('.txt'):
            content = load_txt(file_path)
        else:
            print(f"⚠️  跳过不支持的文件: {filename}")
            continue

        if content:  # 只添加有内容的文档
            documents.append(content)

    print(f"📊 总计加载 {len(documents)} 个文档")
    return documents


# 测试代码（可直接运行）
if __name__ == "__main__":
    # 测试单个PDF
    test_content = load_pdf("data/docs/test_doc.pdf")
    print(f"测试内容预览:\n{test_content[:300]}...")

    # 测试文件夹加载
    docs = load_documents("data/docs/")
    print(f"加载文档数量: {len(docs)}")
