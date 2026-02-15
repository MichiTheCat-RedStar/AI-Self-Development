from os import listdir

def read_tools():
    return f"Вот все файлы в './Tools': {listdir('./Tools')}"

def write_tools(name:str, content:str):
    try:
        with open(name, 'w', encoding='UTF-8') as f:
            f.write(content)
    except Exception as e: return f"'{name}' не удалось создать! {e}"
    else: return f"'{name}' успешно создан!"

def read_main():
    return f"Вот все файлы в '.': {listdir('.')}"

def read_tool_file(name:str):
    with open(f'Tools/{name}', 'r', encoding='UTF-8') as f:
        return f.read()
    
def read_main_file(name:str):
    with open(name, 'r', encoding='UTF-8') as f:
        return f.read()