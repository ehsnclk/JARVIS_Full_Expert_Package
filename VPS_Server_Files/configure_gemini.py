import yaml, os

path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f) or {}

# Set main model to Native Gemini
cfg['model'] = 'gemini-2.5-flash'
cfg['provider'] = 'gemini'

# We don't need to specify base_url for native gemini, it uses the SDK natively.

# Auxiliary configurations
if 'auxiliary' not in cfg:
    cfg['auxiliary'] = {}

for k in ['title_generation', 'web_extract', 'vision']:
    if k not in cfg['auxiliary']:
        cfg['auxiliary'][k] = {}
    cfg['auxiliary'][k]['provider'] = 'gemini'
    cfg['auxiliary'][k]['model'] = 'gemini-2.5-flash'

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)

print('Gemini natively configured in config.yaml')
