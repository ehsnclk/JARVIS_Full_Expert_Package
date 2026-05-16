import yaml, os

path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f) or {}

if 'providers' not in cfg:
    cfg['providers'] = {}

# Register openrouter provider with api key
cfg['providers']['openrouter'] = {
    'api_key': 'sk-or-v1-REDACTED'
}

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)

print('OpenRouter successfully registered in config.yaml')
