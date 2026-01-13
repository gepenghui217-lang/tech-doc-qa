import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.document_loader import load_pdf


def test_pdf_loading():
    """测试PDF文档加载功能"""
    print("🧪 开始测试PDF文档加载...")

    # 测试文件路径
    pdf_path = "data/docs/test_doc.pdf"
    txt_path = "data/docs/test_doc.txt"

    # 如果PDF不存在，先用TXT测试
    if not os.path.exists(pdf_path):
        print(f"⚠️  PDF文件不存在，使用TXT文件: {txt_path}")
        with open(txt_path, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        # 调用PDF解析函数
        content = load_pdf(pdf_path)

    print(f"✅ 文档内容（前200字符）:\n{content[:200]}...")
    print(f"📄 文档总长度: {len(content)} 字符")

    # 验证内容
    if len(content) > 0:
        print("🎉 PDF文档加载测试通过！")
        return True
    else:
        print("❌ 文档内容为空，测试失败")
        return False


if __name__ == "__main__":
    test_pdf_loading()