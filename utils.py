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