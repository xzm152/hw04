# 基于FunASR的语音识别程序

## 项目结构

```
.
├── src/
│   ├── asr.py          # 音频文件识别
│   └── realtime_asr.py # 实时语音识别
├── test/
│   └── test_asr.py     # 测试脚本
├── install_deps.py     # 依赖安装脚本
└── README.md           # 说明文档
```

## 功能说明

1. **音频文件识别**：使用FunASR识别本地音频文件
2. **实时语音识别**：使用麦克风进行实时语音识别（流式识别）

## 依赖项

- Python 3.7+
- FunASR
- sounddevice（用于实时录音）
- numpy

## 安装说明

### 方法一：使用pip安装（推荐）

```bash
# 安装依赖项
python install_deps.py
```

### 方法二：手动安装

1. 安装sounddevice和numpy：
   ```bash
   pip install sounddevice numpy
   ```

2. 安装FunASR：
   ```bash
   pip install funasr
   ```

   **注意**：如果遇到编译错误（如editdistance包编译失败），可以尝试以下方法：
   - 使用Python 3.8-3.10版本
   - 从预编译的wheel文件安装
   - 或者使用FunASR的Docker镜像

## 使用方法

### 1. 音频文件识别

```bash
# 识别音频文件
python src/asr.py --audio path/to/audio.wav
```

### 2. 实时语音识别

```bash
# 启动实时语音识别
python src/realtime_asr.py

# 按 Ctrl+C 停止识别
```

### 3. 测试

```bash
# 运行测试
python test/test_asr.py
```

## 注意事项

1. **音频格式**：推荐使用16kHz采样率、16位PCM格式的WAV文件
2. **实时识别**：需要麦克风权限，确保麦克风正常工作
3. **模型下载**：首次运行时会自动下载模型文件，可能需要一些时间
4. **性能**：实时识别在CPU上可能会有一定延迟，建议使用配备GPU的设备以获得更好的性能

## 故障排除

- **模型下载失败**：检查网络连接，或手动下载模型文件
- **实时识别无响应**：检查麦克风是否正确连接，是否有其他程序占用麦克风
- **识别准确率低**：尝试在安静的环境中使用，或调整麦克风音量

## 参考资料

- [FunASR官方文档](https://github.com/alibaba/FunASR)
- [sounddevice文档](https://python-sounddevice.readthedocs.io/)
