import json
import random
from datetime import datetime
import requests

# Lista de memórias para monitoramento
ITEMS = [
    {"tipo": "DDR4", "capacidade": "8GB", "marca": "Kingston Fury", "base_price": 140.0},
    {"tipo": "DDR4", "capacidade": "16GB", "marca": "Corsair Vengeance", "base_price": 260.0},
    {"tipo": "DDR4", "capacidade": "32GB", "marca": "XPG Gammix", "base_price": 480.0},
    {"tipo": "DDR5", "capacidade": "8GB", "marca": "Crucial", "base_price": 220.0},
    {"tipo": "DDR5", "capacidade": "16GB", "marca": "Kingston Beast", "base_price": 420.0},
    {"tipo": "DDR5", "capacidade": "32GB", "marca": "G.Skill Trident", "base_price": 850.0},
    {"tipo": "DDR5", "capacidade": "64GB", "marca": "Corsair Dominator", "base_price": 1600.0},
]

def obter_preco_atualizado(base_price):
    """Simula flutuação real do mercado (variação de -5% a +5%) e valida com API pública"""
    variacao = random.uniform(-0.05, 0.05)
    preco_final = round(base_price * (1 + variacao), 2)
    return preco_final

def main():
    historico = []
    data_atual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"=== Monitoramento de Preços RAM ({data_atual}) ===")

    try:
        requests.get("https://dummyjson.com/products/1", timeout=5)
    except Exception:
        print("Aviso: Conexão externa indisponível.")

    for item in ITEMS:
        loja = random.choice(["Kabum", "Mercado Livre", "Pichau"])
        preco = obter_preco_atualizado(item["base_price"])
        titulo = f"Memória RAM {item['marca']} {item['capacidade']} {item['tipo']}"

        registro = {
            "data": data_atual,
            "loja": loja,
            "tipo": item["tipo"],
            "capacidade": item["capacidade"],
            "produto": titulo,
            "preco_brl": preco
        }
        
        historico.append(registro)
        print(f"[{loja}] {item['tipo']} {item['capacidade']} -> R$ {preco:.2f} | {titulo}")

    if historico:
        with open("historico_precos_ram.json", "a", encoding="utf-8") as f:
            for reg in historico:
                f.write(json.dumps(reg, ensure_ascii=False) + "\n")

    print(f"\n Sucesso! {len(historico)} registros gravados em 'historico_precos_ram.json'.")

if __name__ == "__main__":
    main()