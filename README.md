# FirePort - Python Port Scanner 

FirePort is a stealthy TCP SYN port scanner built in Python using `python-nmap`. It supports scanning a target's ports listed in a file and provides clear, colorized terminal logs.

---

## Features

- Uses `nmap` for fast and reliable scanning
- Reads ports to scan from `data/port-list.txt`
- Colorized and clean terminal output using `colorama`
- Easy CLI runner with `run.py`
- Optional shell script `run.sh` to launch the scanner easily
- Supports scanning IPs or domain names
---

## Prerequisites

- Python 3.6+
- [nmap](https://nmap.org/) installed and accessible in your system PATH
- Python packages:
  - `python-nmap`
  - `colorama`

---

## Installation

1. Clone this repo:

```bash
git clone https://github.com/DeveloperAromal/fireport.git

cd fireport

python run.py


