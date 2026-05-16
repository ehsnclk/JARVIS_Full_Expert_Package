import yaml, os
path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f)
cfg['model'] = 'gemini/gemini-2.5-flash'
cfg['fallback_providers'] = [{'provider': 'groq', 'model': 'llama-3.3-70b-versatile'}]
with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)
