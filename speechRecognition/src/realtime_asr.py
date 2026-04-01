import sounddevice as sd
import numpy as np
from funasr import AutoModel

def realtime_recognition():
    """
    使用FunASR进行实时语音识别
    """
    print("开始实时语音识别，按 Ctrl+C 停止...")
    
    # 加载FunASR流式模型
    model = AutoModel(model="paraformer-zh-streaming", model_revision="v2.0.4")
    
    # 音频参数
    samplerate = 16000  # 采样率
    channels = 1  # 单声道
    blocksize = 8000  # 每个块的大小（500ms）
    
    # 初始化识别状态
    states = None
    
    def callback(indata, frames, time, status):
        nonlocal states
        if status:
            print(f"状态: {status}")
        
        # 将音频数据转换为float32格式
        audio_data = indata[:, 0].astype(np.float32)
        
        # 流式识别
        result = model.generate(input=audio_data, states=states, is_final=False)
        if result:
            print(f"识别结果: {result[0][0]}")
        states = result[0][1] if len(result) > 0 and len(result[0]) > 1 else states
    
    try:
        # 开始录音
        with sd.InputStream(callback=callback, channels=channels, samplerate=samplerate, blocksize=blocksize):
            while True:
                pass
    except KeyboardInterrupt:
        print("\n语音识别已停止")

def main():
    realtime_recognition()

if __name__ == "__main__":
    main()