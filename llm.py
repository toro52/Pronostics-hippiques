"""Appel à Nemotron-3-Ultra (550B) via une API hébergée compatible OpenAI.
Deux routes au choix :
  nvidia : build.nvidia.com, clé dans NVIDIA_API_KEY
  hf     : Hugging Face Inference Providers, jeton dans HF_TOKEN
Usage : python llm.py [--via nvidia|hf] "ta question"
        from llm import demander; demander("...", via="hf")
"""
import argparse, os, sys
import requests

ROUTES = {
    'nvidia': ('https://integrate.api.nvidia.com/v1/chat/completions',
               'nvidia/nemotron-3-ultra-550b-a55b', 'NVIDIA_API_KEY'),
    'hf': ('https://router.huggingface.co/v1/chat/completions',
           'nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16', 'HF_TOKEN'),
}

def demander(prompt, via='nvidia', systeme=None, max_tokens=2048, temperature=0.6):
    url, modele, var = ROUTES[via]
    msgs = ([{'role': 'system', 'content': systeme}] if systeme else []) + [{'role': 'user', 'content': prompt}]
    r = requests.post(url, timeout=300,
                      headers={'Authorization': f"Bearer {os.environ.get(var, 'x')}"},
                      json={'model': modele, 'messages': msgs, 'max_tokens': max_tokens, 'temperature': temperature})
    if r.status_code != 200:
        raise RuntimeError(f'{via} HTTP {r.status_code} : {r.text[:300]}')
    return r.json()['choices'][0]['message']['content']

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--via', choices=ROUTES, default='nvidia')
    a.add_argument('prompt', nargs='+')
    args = a.parse_args()
    try:
        print(demander(' '.join(args.prompt), via=args.via))
    except RuntimeError as e:
        sys.exit(str(e))
