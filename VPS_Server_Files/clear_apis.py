import yaml, os

def clear_yaml_keys(filepath):
    if not os.path.exists(filepath): return
    with open(filepath, 'r') as f:
        cfg = yaml.safe_load(f) or {}
    
    # Clear providers and auxiliary api keys
    if 'providers' in cfg:
        cfg['providers'] = {}
    if 'auxiliary' in cfg:
        for k in cfg['auxiliary']:
            if isinstance(cfg['auxiliary'][k], dict):
                cfg['auxiliary'][k].pop('api_key', None)
                cfg['auxiliary'][k].pop('base_url', None)
    
    with open(filepath, 'w') as f:
        yaml.dump(cfg, f, default_flow_style=False)

clear_yaml_keys(os.path.expanduser('~/.hermes/config.yaml'))
print('Cleared config.yaml')
