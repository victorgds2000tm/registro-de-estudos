"""Registro simples de estudos.

Primeiro programa em Python de Victor Gabriel dos Santos,
estudante de Engenharia de Software.
"""

from datetime import date


def main():
    nome = "Victor Gabriel dos Santos"
    temas = ["Java", "Python", "Inteligência Artificial"]

    print(f"Registro de estudos de {nome}")
    print(f"Data: {date.today().strftime('%d/%m/%Y')}")
    print("Temas de estudo:")
    for tema in temas:
        print(f"- {tema}")


if __name__ == "__main__":
    main()
