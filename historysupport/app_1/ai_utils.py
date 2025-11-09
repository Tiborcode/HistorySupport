import os
import re
import requests
import huspacy
import numpy as np
import tensorflow as tf
from keras_preprocessing.text import Tokenizer
from keras_preprocessing.sequence import pad_sequences
import spacy
from datetime import datetime
import json
from typing import List, Tuple, Dict
from openai import OpenAI
#sk-9986b11d2d824b71a90bc705afa0af5a
#DeepSeek api key
"""
try:
    import openai
except Exception:
    openai = None
OPENAI_API_KEY = ""
"""
DEEPSEEK_API_KEY = "sk-9986b11d2d824b71a90bc705afa0af5a"

def call_deepSeek_generate(text, n_questions=5):
    url = "https://api.deepseek.com/chat/completions"
    api_key = DEEPSEEK_API_KEY

    client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "Te egy magyarországi történelemtanár vagy"},
            {"role": "user", "content": f"Készíts {n_questions} darab kérdést a köbetkező szövegből: {text}"},
            {"role": "user", "content": f"Adj meg minden kérdéshez 4 lehetőséget (A,B,C,D) és jelezd a helyes betűt külön 'Helyes:' sorban"},
        ],
        stream=False, temperature=1.2, #response_format={'type': 'json_object'} Ttemperature over 1.0 supports flexibility and reduces aiming for precise response
    )

    #manage costs:
    cache_hits = response.usage.prompt_cache_hit_tokens
    cache_misses = response.usage.prompt_cache_miss_tokens
    print(f"Cache hits: {cache_hits}")
    print(f"Cache misses: {cache_misses}")

    result = response.choices[0].message.content
    print(response.choices[0].message.content)

    return result


# Simple offline fallback: extract sentences and make cloze-style questions
def offline_generate_simple(text, n_questions=5):
    # split into sentences, pick nouns / years heuristically
    #import re
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    questions = []
    for s in sentences:
        if len(questions) >= n_questions:
            break
        # look for 4-digit year or proper noun (capital letter word)
        #import re
        year = re.search(r'\b(\d{4})\b', s)
        if year:
            q = s.replace(year.group(1), '_____')
            options = [year.group(1), str(int(year.group(1)) + 1), str(int(year.group(1)) - 1), '1900']
            correct = 'A'
            questions.append({'q': q, 'opts': options, 'correct': correct})
            continue
        # fallback: pick a capitalized word inside the sentence
        caps = re.findall(r'\b([A-ZÁÉÍÓÖŐÚÜŰ][a-záéíóúűöüő-]{2,})\b', s)
        if caps:
            term = caps[0]
            q = s.replace(term, '_____')
            options = [term, 'Példa1', 'Példa2', 'Példa3']
            correct = 'A'
            questions.append({'q': q, 'opts': options, 'correct': correct})
    # if not enough, add generic Qs
    while len(questions) < n_questions:
        questions.append({'q': 'Melyik évben kezdődött...?', 'opts': ['1914', '1920', '1800', '1848'], 'correct': 'D'})
    # render to text similar to OpenAI output
    out = ''
    for i, it in enumerate(questions, start=1):
        out += f"{i}. {it['q']}\nA) {it['opts'][0]}\nB) {it['opts'][1]}\nC) {it['opts'][2]}\nD) {it['opts'][3]}\nHelyes: {it['correct']}\n\n"
    return out



