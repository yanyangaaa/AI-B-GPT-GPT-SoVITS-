# persona.py
import os

PERSONA_FILE = persona.txt

def load_persona() - str
    
    从 persona.txt 文件读取人设内容
    
    if not os.path.exists(PERSONA_FILE)
        raise FileNotFoundError(
            f缺少 {PERSONA_FILE} 文件，请先新建并写入人设内容。
        )
    with open(PERSONA_FILE, r, encoding=utf-8) as f
        return f.read().strip()
