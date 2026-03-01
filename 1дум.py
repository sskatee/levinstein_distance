import Levenshtein
from fuzzywuzzy import fuzz
from lev_dist import *
import time

def compare_texts(text1,text2):
    results = {}

    # Свой код
    start = time.time()
    dist_custom = levenshtein_distance(text1, text2)
    results['Дамерау-Левенштейн'] = time.time() - start

    # библиотека python-Levenshtein
    start = time.time()
    dist_lev = Levenshtein.distance(text1, text2)
    results['python-Levenshtein'] = time.time() - start

    # fuzzywuzzy (использует Levenshtein под капотом)
    start = time.time()
    ratio = fuzz.ratio(text1, text2)
    results['fuzzywuzzy_ratio'] = ratio
    results['fuzzywuzzy_time'] = time.time() - start

    return results

print(compare_texts(read_docx_text(r'C:\Users\Windows\Documents\лабрадор.docx'), read_docx_text(r'C:\Users\Windows\Documents\гибралтар.docx')))