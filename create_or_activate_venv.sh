#!/bin/bash

read -p "Enter the venv directory name: " dir_name

if [ ! -d $dir_name ]; then
  echo "Generating venv"
  python3 -m venv $dir_name
  echo "Activating venv"
  source $dir_name/bin/activate
  echo "Installing requirements"
  pip install -r requirements.txt
else
  echo "Activating venv"
  source $dir_name/bin/activate
fi
