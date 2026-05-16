#!/bin/bash
cd ~/hermes-agent
python3 -m venv venv
. venv/bin/activate
pip install -r requirements.txt
pip install -e .
