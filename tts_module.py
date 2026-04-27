import torch
import soundfile as sf
from pathlib import Path

# =========================
# 配置 TTS 模型
# =========================
MODEL_PATH = r"C:\Users\14859\Desktop\complete\Tool\花火_ZH-e10.ckpt"  # 替换为你的模型路径
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# 假设你使用的是 VITS / SoVITS 模型
# 这里用一个简单封装，生成音频到文件，然后播放
class TTS:
    def __init__(self, model_path=MODEL_PATH):
        self.model_path = model_path
        # TODO: 根据模型加载方法修改
        # self.model = load_model(model_path).to(DEVICE)
    
    def synthesize(self, text: str, out_path="output.wav"):
        # TODO: 根据模型生成音频
        # waveform = self.model.infer(text)
        # sf.write(out_path, waveform.cpu().numpy(), 24000)
        print(f"[TTS] 模拟生成音频: {text} -> {out_path}")
        return out_path

def play_audio(file_path):
    # 简单使用 sounddevice 播放
    import sounddevice as sd
    import soundfile as sf
    data, samplerate = sf.read(file_path)
    sd.play(data, samplerate)
    sd.wait()
