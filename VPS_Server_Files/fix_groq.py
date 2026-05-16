import yaml, os

# Update config.yaml to use groq provider properly
path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f)

cfg['model'] = 'llama-3.3-70b-versatile'
if 'providers' in cfg:
    cfg['providers']['default'] = 'groq'
if 'fallback_providers' in cfg:
    del cfg['fallback_providers']

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)
print('Config updated: model=llama-3.3-70b-versatile provider=groq')
