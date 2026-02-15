# Загрузка всяких настроек, библиотек и прочего...
try: # Импорт библиотек
    print('Импорт библиотек...', end='', flush=True)
    import configparser
    import ollama
    import os
    import json as JSON
except Exception as e: print('\b'*32+'Ошибка импорта библиотек!', e)
else: print('\b'*32+'Импорт библиотек завершён')

try: # Загрузка настроек
    print('Загрузка настроек...', end='', flush=True)
    config = configparser.ConfigParser()
    config.read('Settings.ini')
    MODEL = config['Model Settings']['Model']
    CPU = config.getint('Model Settings', 'CPU')
    TOOLS = []
    with open(f'Prompt.txt', 'r', encoding='utf-8') as f: PROMPT = f.read()
    History = [{'role': 'system', 'content': PROMPT}]
except Exception as e: print('\b'*32+'Ошибка загрузки настроек!', e)
else: print('\b'*32+'Загрузка настроек завершена')


# Функции для работы модели
def add_tool(python:str, json:str): # Функция для включения инструмента
    try:
        with open(f'Tools/{json}', 'r', encoding='utf-8') as f:
            data = JSON.load(f)
            TOOLS.append(data)
        with open(f'Tools/{python}', 'r', encoding='utf-8') as f:
            data = f.read()
            exec(data, globals())
    except Exception as e: return f"'{python}' и '{json}' не удалось загрузить! {e}"
    else: return f"'{python}' и '{json}' успешно загружены!"

TOOLS.append(
{
  "type": "function",
  "function": {
    "name": "add_tool",
    "description": "Загрузить и включить инструмент из файлов Python и JSON в папке './Tools'",
    "parameters": {
      "type": "object",
      "properties": {
        "python": {
          "type": "string",
          "description": "Имя Python файла с реализацией функций инструмента, с расширением .py"
        },
        "json": {
          "type": "string",
          "description": "Имя JSON файла с описанием инструмента, с расширением .json"
        }
      },
      "required": ["python", "json"]
    }
  }
}
)


# Основной цикл
while True:
    try:
        response = ollama.chat(model=MODEL, messages=History, options={'num_thread': CPU, 'repeat_penalty': 1.0, 'keep_alive': 60, 'num_predict': 1024}, tools=TOOLS)
        answer = response['message']['content']
        if response.get('message', {}).get('tool_calls'):
            for tool_call in response['message']['tool_calls']:
                function_name = tool_call['function']['name']
                function_argument = tool_call['function']['arguments']
                arguments, step = '', 0
                for i in function_argument:
                    if step > 0: arguments += ', '
                    function_content = str(function_argument.get(i))
                    arguments += f'{i} = r\'\'\'{function_content}\'\'\''
                    step += 1
                tool_content = str(eval(f'{function_name}({arguments})'))
                History.append({"role": "tool", "content": tool_content})
        os.system('cls' if os.name == 'nt' else 'clear')
        for i in History:
            print(i)
    except Exception as e:
        History.append({'role': 'system', 'content': f'Ошибка: {e}'})
    else:
        if answer: History.append({'role': 'assistant', 'content': answer})