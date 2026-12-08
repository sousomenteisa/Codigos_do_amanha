"""
Script para o professor: gera colaboradores.csv com padrões intencionais.
Execute uma vez: python gerar_colaboradores.py
"""

import random
import csv
from pathlib import Path

random.seed(42)

DEPARTAMENTOS = {
    "Marketing": {"qtd": 18, "salario_base": 4200, "salario_var": 800},
    "Vendas": {"qtd": 15, "salario_base": 4800, "salario_var": 1500},
    "TI": {"qtd": 10, "salario_base": 7500, "salario_var": 2000},
    "RH": {"qtd": 8, "salario_base": 4500, "salario_var": 600},
    "Financeiro": {"qtd": 9, "salario_base": 5800, "salario_var": 900},
}

CARGOS_POR_DEPT = {
    "Marketing": ["Analista", "Coordenador", "Estagiário"],
    "Vendas": ["Representante", "Gerente", "Estagiário"],
    "TI": ["Desenvolvedor", "Analista de Dados", "Tech Lead"],
    "RH": ["Analista", "Coordenador", "Estagiário"],
    "Financeiro": ["Analista", "Controller", "Estagiário"],
}

HABILIDADES_POR_DEPT = {
    "Marketing": ["Canva", "Excel", "Redes Sociais", "Copywriting"],
    "Vendas": ["Negociação", "Excel", "CRM", "Comunicação"],
    "TI": ["Python", "SQL", "Git", "JavaScript"],
    "RH": ["Excel", "Recrutamento", "Comunicação", "LGPD"],
    "Financeiro": ["Excel", "Power BI", "Contabilidade", "SQL"],
}

NOMES = [
    "Ana Silva", "Bruno Costa", "Carla Mendes", "Diego Alves", "Elena Rocha",
    "Felipe Nunes", "Gabriela Lima", "Henrique Souza", "Isabela Ferreira",
    "João Pedro", "Karina Dias", "Lucas Martins", "Mariana Teixeira",
    "Nicolas Barbosa", "Olivia Campos", "Paulo Ribeiro", "Quitéria Santos",
    "Rafael Gomes", "Sofia Carvalho", "Thiago Araújo", "Úrsula Pinto",
    "Victor Melo", "Wanessa Cruz", "Xavier Lopes", "Yasmin Freitas",
    "Zeca Pagodinho", "Amanda Reis", "Bernardo Castro", "Camila Duarte",
    "Daniel Moura", "Elisa Prado", "Fábio Cardoso", "Giovana Vieira",
    "Hugo Bastos", "Ingrid Farias", "Júlia Neves", "Kleber Andrade",
    "Larissa Borges", "Miguel Pacheco", "Natália Cunha", "Otávio Ramos",
    "Patrícia Monteiro", "Renato Peixoto", "Sabrina Torres", "Túlio Nascimento",
    "Valentina Azevedo", "William Fogaça", "Yuri Santana", "Zilda Moraes",
    "Alice Barros", "Caio Henriques", "Débora Matos", "Eduardo Siqueira",
    "Flávia Corrêa", "Gustavo Paiva", "Helena Queiroz", "Igor Valente",
    "Jéssica Amorim", "Kevin Drummond", "Letícia Coelho",
]

MODALIDADES = ["Presencial", "Híbrido", "Remoto"]

colaboradores = []
idx_nome = 0

for dept, info in DEPARTAMENTOS.items():
    for _ in range(info["qtd"]):
        cargo = random.choice(CARGOS_POR_DEPT[dept])
        idade = random.randint(22, 55) if dept != "TI" else random.randint(22, 38)
        anos_exp = max(0, idade - 22 - random.randint(0, 3))

        salario = info["salario_base"] + random.randint(-info["salario_var"], info["salario_var"])
        if cargo == "Estagiário":
            salario = random.randint(1200, 1800)
        elif cargo in ("Gerente", "Tech Lead", "Controller"):
            salario += random.randint(1500, 3500)

        habilidades = random.sample(HABILIDADES_POR_DEPT[dept], k=random.randint(2, 3))
        if dept == "TI" and "Python" not in habilidades:
            habilidades[0] = "Python"

        colaboradores.append({
            "nome": NOMES[idx_nome % len(NOMES)],
            "departamento": dept,
            "cargo": cargo,
            "idade": idade,
            "anos_experiencia": anos_exp,
            "salario": salario,
            "modalidade": random.choice(MODALIDADES),
            "habilidades": ", ".join(habilidades),
        })
        idx_nome += 1

# Outlier intencional: estagiário com salário altíssimo (erro de cadastro — boa conversa em sala)
colaboradores.append({
    "nome": "Erro Sistêmico",
    "departamento": "RH",
    "cargo": "Estagiário",
    "idade": 23,
    "anos_experiencia": 0,
    "salario": 12000,
    "modalidade": "Remoto",
    "habilidades": "Excel, Recrutamento",
})

random.shuffle(colaboradores)

output = Path(__file__).parent / "colaboradores.csv"
with open(output, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=colaboradores[0].keys())
    writer.writeheader()
    writer.writerows(colaboradores)

print(f"Arquivo gerado: {output} ({len(colaboradores)} colaboradores)")
