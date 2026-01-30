#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AnyEncrypt 使用示例
演示如何使用 AnyEncrypt 进行文本和文件的加密解密操作
"""

from anyencrypt import encrypt_text, decrypt_text, encrypt_file, decrypt_file
import os


def demo_text_encryption():
    """演示文本加密和解密"""
    print("=" * 60)
    print("示例 1: 文本加密和解密")
    print("=" * 60)
    
    # 原始文本
    original_text = "这是一条需要加密的秘密消息！Hello World!"
    password = "my-secure-password-123"
    
    print(f"原始文本: {original_text}")
    print(f"密码: {password}")
    print()
    
    # 加密文本
    encrypted_text = encrypt_text(original_text, password)
    print(f"加密后: {encrypted_text}")
    print()
    
    # 解密文本
    decrypted_text = decrypt_text(encrypted_text, password)
    print(f"解密后: {decrypted_text}")
    print()
    
    # 验证
    if original_text == decrypted_text:
        print("✓ 加密解密成功！原始文本与解密文本一致")
    else:
        print("✗ 加密解密失败！")
    print()


def demo_file_encryption():
    """演示文件加密和解密"""
    print("=" * 60)
    print("示例 2: 文件加密和解密")
    print("=" * 60)
    
    # 创建一个示例文件
    test_file = "test_secret.txt"
    encrypted_file = "test_secret.encrypted"
    decrypted_file = "test_secret_decrypted.txt"
    password = "my-file-password-456"
    
    # 写入测试内容
    original_content = """这是一个测试文件
包含多行文本
需要加密保护的敏感信息
Line 1: Secret data
Line 2: More secret data
Line 3: 保密内容"""
    
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write(original_content)
    
    print(f"创建测试文件: {test_file}")
    print(f"文件内容:\n{original_content}")
    print()
    
    # 加密文件
    print(f"正在加密文件到: {encrypted_file}")
    encrypt_file(test_file, encrypted_file, password)
    print("✓ 文件加密完成")
    print()
    
    # 显示加密文件大小
    encrypted_size = os.path.getsize(encrypted_file)
    print(f"加密文件大小: {encrypted_size} 字节")
    print()
    
    # 解密文件
    print(f"正在解密文件到: {decrypted_file}")
    decrypt_file(encrypted_file, decrypted_file, password)
    print("✓ 文件解密完成")
    print()
    
    # 读取解密后的内容
    with open(decrypted_file, 'r', encoding='utf-8') as f:
        decrypted_content = f.read()
    
    print(f"解密后的内容:\n{decrypted_content}")
    print()
    
    # 验证
    if original_content == decrypted_content:
        print("✓ 文件加密解密成功！原始内容与解密内容一致")
    else:
        print("✗ 文件加密解密失败！")
    print()
    
    # 清理临时文件
    try:
        cleanup = input("是否删除测试文件？(y/n): ").lower()
        if cleanup == 'y':
            for file in [test_file, encrypted_file, decrypted_file]:
                if os.path.exists(file):
                    os.remove(file)
                    print(f"已删除: {file}")
    except EOFError:
        print("\n(非交互模式，保留测试文件)")
    print()


def demo_wrong_password():
    """演示使用错误密码解密"""
    print("=" * 60)
    print("示例 3: 使用错误密码解密（演示安全性）")
    print("=" * 60)
    
    original_text = "秘密消息"
    correct_password = "correct-password"
    wrong_password = "wrong-password"
    
    print(f"原始文本: {original_text}")
    print(f"正确密码: {correct_password}")
    print()
    
    # 使用正确密码加密
    encrypted_text = encrypt_text(original_text, correct_password)
    print(f"加密后: {encrypted_text}")
    print()
    
    # 尝试使用错误密码解密
    print(f"尝试使用错误密码解密: {wrong_password}")
    try:
        decrypted_text = decrypt_text(encrypted_text, wrong_password)
        print(f"✗ 不应该成功！解密结果: {decrypted_text}")
    except Exception as e:
        print(f"✓ 解密失败（这是预期的）")
        print(f"错误信息: {type(e).__name__}")
    print()


def main():
    """主函数"""
    print("\n" + "=" * 60)
    print("AnyEncrypt 加密解密示例程序")
    print("=" * 60)
    print()
    
    try:
        # 演示文本加密
        demo_text_encryption()
        
        # 演示文件加密
        demo_file_encryption()
        
        # 演示错误密码
        demo_wrong_password()
        
        print("=" * 60)
        print("所有示例演示完成！")
        print("=" * 60)
        
    except ImportError:
        print("错误: 未安装 anyencrypt")
        print("请运行: pip install anyencrypt")
    except Exception as e:
        print(f"发生错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
