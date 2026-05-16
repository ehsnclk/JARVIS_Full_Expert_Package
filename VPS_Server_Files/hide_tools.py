import yaml, os

path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f) or {}

if 'display' not in cfg:
    cfg['display'] = {}

cfg['display']['tool_progress'] = 'none'

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)

print('Tool progress disabled in config.yaml')
