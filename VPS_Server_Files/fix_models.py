import yaml, os
path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f)

cfg['model'] = 'groq/llama-3.3-70b-versatile'
cfg['fallback_providers'] = [{'provider': 'gemini', 'model': 'gemini-1.5-flash'}]
if 'providers' in cfg and 'default' in cfg['providers']:
    cfg['providers']['default'] = 'groq'

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)
