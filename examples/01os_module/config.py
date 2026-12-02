#!/usr/bin/env python3
import os, sys
AWS_REGION='eu-west-1' 
DEPLOY_ENV='prod' 
APP_VERSION='1.4.2' 
REQUIRED = ["AWS_REGION", "DEPLOY_ENV", "APP_VERSION"]
OPTIONAL = {"LOG_LEVEL": "INFO", "TIMEOUT": "30"}

missing = [k for k in REQUIRED if not os.environ.get(k)]
if missing:
    print(f"ERROR: missing env vars: {', '.join(missing)}", file=sys.stderr)
    sys.exit(1)

cfg = {k: os.environ[k] for k in REQUIRED}
cfg.update({k: os.environ.get(k, d) for k, d in OPTIONAL.items()})
print(cfg)