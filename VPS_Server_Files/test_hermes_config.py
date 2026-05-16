import yaml, os

path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f)

cfg['model'] = 'llama-3.3-70b-versatile'
cfg['provider'] = 'openai'

if 'providers' not in cfg:
    cfg['providers'] = {}
cfg['providers']['openai'] = {
    'base_url': 'https://api.groq.com/openai/v1',
    'api_key': 'gsk_REDACTED'
}

# Fix auxiliary clients to not use the broken auto-detect
if 'auxiliary' not in cfg:
    cfg['auxiliary'] = {}
for k in ['title_generation', 'web_extract', 'vision']:
    if k not in cfg['auxiliary']:
        cfg['auxiliary'][k] = {}
    cfg['auxiliary'][k]['provider'] = 'openai'
    cfg['auxiliary'][k]['model'] = 'llama-3.3-70b-versatile'
    cfg['auxiliary'][k]['base_url'] = 'https://api.groq.com/openai/v1'
    cfg['auxiliary'][k]['api_key'] = 'gsk_REDACTED'

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)

print('Config patched natively!')
