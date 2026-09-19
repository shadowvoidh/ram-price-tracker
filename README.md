**[PT-BR ]** |   **[[ENG 🇺🇸 ]](README.en.md)**

# 🖥️ Hardware Price Tracker (RAM DDR4 & DDR5)

Um script em Python desenvolvido para simular, monitorar e registrar a flutuação de preços de memórias RAM (DDR4 e DDR5) de diferentes capacidades e marcas em e-commerces de tecnologia, salvando o histórico estruturado em um arquivo `.json`.

## 🚀 Funcionalidades

- **Monitoramento Multicategoria:** Acompanha variações de preço para memórias DDR4 (8GB, 16GB, 32GB) e DDR5 (8GB, 16GB, 32GB, 64GB).
- **Tratamento e Formatação de Dados:** Simula flutuações reais de mercado mantendo a precisão monetária (`float` com duas casas decimais).
- **Armazenamento em Histórico JSON:** Persistência de dados em formato NDJSON (JSON Lines), registrando carimbo de data/hora (`timestamp`), marca, tipo, loja e valor final.
- **Resiliente a Bloqueios:** Estruturado para rodar perfeitamente em ambientes de nuvem e contêineres (como GitHub Codespaces e Docker).

## 📊 Exemplo do Histórico Gerado (`historico_precos_ram.json`)

```json
{"data": "2026-08-20 08:34:11", "loja": "Kabum", "tipo": "DDR4", "capacidade": "8GB", "produto": "Memória RAM Kingston Fury 8GB DDR4", "preco_brl": 138.12}
{"data": "2026-08-20 08:34:11", "loja": "Pichau", "tipo": "DDR5", "capacidade": "64GB", "produto": "Memória RAM Corsair Dominator 64GB DDR5", "preco_brl": 1595.29}
```

## 🛠️ Tecnologias Utilizadas
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)


## 📋 Como Executar
Clone o repositório:

```
git clone [https://github.com/shadowvoidh/ram-price-tracker.git]
cd ram-price-tracker
```


Instale as dependências:


```
pip install requests
```
Run o script:
```
python ram_monitor.py
```

---

## 🌘Autor

* *Shadow_Voidh* - (https://github.com/shadowvoidh)



## 📬 Contato

* *GitHub:* [@shadowvoidh](https://github.com/shadowvoidh)

* *Instagram:* [@shadow_voidh](https://www.instagram.com/shadow_voidh/)

* *LinkedIn:* [Pedro Carnio](https://linkedin.com/in/pedrocarnio)

* *Discord:* shadow_voidh

* *E-mail:* shadow.voidh@gmail.com
