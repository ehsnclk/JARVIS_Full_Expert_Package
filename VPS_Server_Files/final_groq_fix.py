import yaml, os

path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f)

# Set top-level provider explicitly
cfg['model'] = 'llama-3.3-70b-versatile'
cfg['provider'] = 'openai'  # Use openai provider with Groq base URL

# Remove fallback and old providers
if 'fallback_providers' in cfg:
    del cfg['fallback_providers']

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)
print('Done: model=llama-3.3-70b-versatile, provider=openai (Groq)')
