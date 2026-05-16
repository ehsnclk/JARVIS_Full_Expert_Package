import yaml, os
path = os.path.expanduser('~/.hermes/config.yaml')
with open(path, 'r') as f:
    cfg = yaml.safe_load(f)

# Remove the 'gemini/' prefix - the native adapter adds /models/ itself
cfg['model'] = 'gemini-2.5-flash'
if 'fallback_providers' in cfg:
    del cfg['fallback_providers']
if 'providers' in cfg and 'default' in cfg['providers']:
    cfg['providers']['default'] = 'gemini'

with open(path, 'w') as f:
    yaml.dump(cfg, f, default_flow_style=False)
print('Done. Model set to: gemini-2.5-flash')
