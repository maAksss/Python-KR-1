import sys
import module3

def is_point_in_triangle(x, y, a, b):
    """
    Перевіряє, чи належить точка A(x,y) трикутнику з вершинами (a,0), (0,b), (0,0).
    """
    area2_main = abs(a * b)
    area2_1 = abs(a * y)
    area2_2 = abs(x * b)
    area2_3 = abs(x * (-b) + a * (b - y))
    
    return area2_main == (area2_1 + area2_2 + area2_3)

def translate_text(text, target_lang):
    """
    Обгортка для функції з module3.
    """
    target_lang = target_lang.lower()
    if target_lang == "uk":
        return text
    
    translated = module3.TransLate(text, "uk", target_lang)
    
    if translated.startswith("Помилка"):
        return text
        
    return translated

def format_num(val):
    """Допоміжна функція: відкидає .0 у дійсних чисел для виводу"""
    return int(val) if val == int(val) else val


FILENAME = "MyData.txt"

def main():
    data = {}
    read_success = False

    try:
        with open(FILENAME, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines:
                if '=' in line:
                    key, value = line.strip().split('=', 1)
                    data[key.strip()] = value.strip()
            
            if not all(k in data for k in ("a", "b", "x", "y", "lang")):
                raise ValueError("Неповні дані у файлі")

            data["a"] = int(data["a"])
            data["b"] = int(data["b"])
            data["x"] = float(data["x"])
            data["y"] = float(data["y"])
            
            read_success = True
            
    except (FileNotFoundError, ValueError, KeyError):
        try:
            ab_input = input("Введіть числа a, b: ").split()
            a, b = int(ab_input[0]), int(ab_input[1])
            
            xy_input = input("Введіть координати точки А(x,y): ").split()
            x, y = float(xy_input[0]), float(xy_input[1])
            
            lang = input("Введіть мову інтерфейсу: ").strip().lower()
            
            with open(FILENAME, 'w', encoding='utf-8') as f:
                f.write(f"a={a}\n")
                f.write(f"b={b}\n")
                f.write(f"x={x}\n")
                f.write(f"y={y}\n")
                f.write(f"lang={lang}\n")
            
            print(f"Дані збережено в файл {FILENAME}")
            
        except (IndexError, ValueError):
            print("Помилка: введено некоректні дані.")
            
        sys.exit(0)

    if read_success:
        lang = data["lang"].lower()
        
        if lang not in module3.SUPPORTED_LANGS.values():
            lang = "uk"
            
        a = data["a"]
        b = data["b"]
        x = format_num(data["x"])
        y = format_num(data["y"])

        lang_name_en = module3.CodeLang(lang).capitalize()
        translated_lang_name = translate_text(lang_name_en, lang)

        txt_lang = f"Мова: {translated_lang_name}"
        txt_ab = f"Числа a, b: {a} {b}"
        txt_xy = f"Координати точки А(x,y): {x} {y}"

        is_inside = is_point_in_triangle(data["x"], data["y"], a, b)
        
        if is_inside:
            txt_res = f"Точка A({x}, {y}) належить трикутнику з вершинами ({a},0), (0,{b}), (0,0)."
        else:
            txt_res = f"Точка A({x}, {y}) не належить трикутнику з вершинами ({a},0), (0,{b}), (0,0)."

        print(translate_text(txt_lang, lang))
        print(translate_text(txt_ab, lang))
        print(translate_text(txt_xy, lang))
        print(translate_text(txt_res, lang))

if __name__ == "__main__":
    main()