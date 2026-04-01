import subprocess
import sys

def install_dependencies():
    """
    安装FunASR和其他必要的依赖包
    """
    print("正在安装依赖包...")
    
    # 安装FunASR
    subprocess.run([sys.executable, "-m", "pip", "install", "funasr"], check=True)
    
    # 安装sounddevice用于实时录音
    subprocess.run([sys.executable, "-m", "pip", "install", "sounddevice"], check=True)
    
    # 安装numpy
    subprocess.run([sys.executable, "-m", "pip", "install", "numpy"], check=True)
    
    print("依赖包安装完成")

def main():
    install_dependencies()

if __name__ == "__main__":
    main()