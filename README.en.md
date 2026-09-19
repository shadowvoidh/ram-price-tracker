**[PT-BR](README.md)** | 🇺🇸 **[English]**

# 🖥️ Hardware Price Tracker (RAM DDR4 & DDR5)

A Python script designed to simulate, monitor, and record price fluctuations for RAM (DDR4 & DDR5) across various capacities and brands in tech e-commerce stores, saving the structured history into a  .json file.

## 🚀 Features

- **Multi-category Monitoring:** Tracks price variations for DDR4 (8GB, 16GB, 32GB) and DDR5 (8GB, 16GB, 32GB, 64GB) memory sticks.

- **Data Handling & Formatting:** Simulates realistic market fluctuations while maintaining monetary precision (float rounded to two decimal places).

- **JSON History Storage:** Persists data in NDJSON (JSON Lines) format, logging timestamps (timestamp), brand, type, store, and final price.

- **Block-Resilient:** Structured to run smoothly in cloud and container environments (such as GitHub Codespaces and Docker).

## 📊 Sample Output History (`historico_precos_ram.json`)

```json
{"data": "2026-08-20 08:34:11", "loja": "Kabum", "tipo": "DDR4", "capacidade": "8GB", "produto": "Memória RAM Kingston Fury 8GB DDR4", "preco_brl": 138.12}
{"data": "2026-08-20 08:34:11", "loja": "Pichau", "tipo": "DDR5", "capacidade": "64GB", "produto": "Memória RAM Corsair Dominator 64GB DDR5", "preco_brl": 1595.29}
```

## 🛠️ Built With
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)


## 📋 How to Run
Clone the repository
```
git clone [https://github.com/shadowvoidh/ram-price-tracker.git]
cd ram-price-tracker
```


Install dependencies:


```
pip install requests
```
Run the script:
```
python ram_monitor.py
```


como é

## 🌘Author

* *Shadow_Voidh* - (https://github.com/shadowvoidh)



## 📬 Contact

* *GitHub:* [@shadowvoidh](https://github.com/shadowvoidh)

* *Instagram:* [@shadow_voidh](https://www.instagram.com/shadow_voidh/)

* *LinkedIn:* [Pedro Carnio](https://linkedin.com/in/pedrocarnio)

* *Discord:* shadow_voidh

* *E-mail:* shadow.voidh@gmail.com
