import os
import sys

# 添加src目录到路径
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from asr import recognize_audio_file

def test_audio_recognition():
    """
    测试音频文件识别功能
    """
    print("测试音频文件识别...")
    
    # 测试音频文件路径（请根据实际情况修改）
    test_audio = "test_audio.wav"
    
    if os.path.exists(test_audio):
        result = recognize_audio_file(test_audio)
        print(f"测试结果: {result}")
    else:
        print(f"测试音频文件 {test_audio} 不存在，请先录制测试音频")

def main():
    test_audio_recognition()

if __name__ == "__main__":
    main()