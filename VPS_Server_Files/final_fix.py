import yaml, os
path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f)

cfg['model'] = 'gemini/gemini-1.5-flash-latest'
cfg['fallback_providers'] = [{'provider': 'openai', 'model': 'llama-3.3-70b-versatile'}]
if 'providers' in cfg and 'default' in cfg['providers']:
    cfg['providers']['default'] = 'gemini'

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)
