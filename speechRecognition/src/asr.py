import os
import argparse
from funasr import AutoModel

def recognize_audio_file(audio_path):
    """
    使用FunASR识别音频文件
    """
    print(f"正在识别音频文件: {audio_path}")
    
    # 加载FunASR模型
    model = AutoModel(model="paraformer-zh", model_revision="v2.0.4", 
                     vad_model="fsmn-vad", vad_model_revision="v2.0.4",
                     punc_model="ct-punc", punc_model_revision="v2.0.4")
    
    # 识别音频文件
    result = model(audio_path)
    
    print("识别结果:")
    print(result[0][0])
    
    return result[0][0]

def main():
    parser = argparse.ArgumentParser(description="FunASR语音识别程序")
    parser.add_argument("--audio", type=str, help="音频文件路径")
    args = parser.parse_args()
    
    if args.audio:
        if os.path.exists(args.audio):
            recognize_audio_file(args.audio)
        else:
            print(f"错误: 音频文件 {args.audio} 不存在")
    else:
        print("请提供音频文件路径，例如: python asr.py --audio audio.wav")

if __name__ == "__main__":
    main()