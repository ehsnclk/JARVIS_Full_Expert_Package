import yaml, os

path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f)

cfg['model'] = 'google/gemini-2.5-flash'
cfg['provider'] = 'openrouter'

# Set max_tokens to bypass OpenRouter balance check
cfg['max_tokens'] = 4096

if 'providers' not in cfg:
    cfg['providers'] = {}
cfg['providers']['openrouter'] = {}

# Fix auxiliary clients to match
if 'auxiliary' not in cfg:
    cfg['auxiliary'] = {}
for k in ['title_generation', 'web_extract', 'vision']:
    if k not in cfg['auxiliary']:
        cfg['auxiliary'][k] = {}
    cfg['auxiliary'][k]['provider'] = 'openrouter'
    cfg['auxiliary'][k]['model'] = 'google/gemini-2.5-flash'
    cfg['auxiliary'][k]['max_tokens'] = 4096

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)

print('Config patched for OpenRouter natively!')
