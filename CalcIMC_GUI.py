import sqlite3
from pathlib import Path

conn = sqlite3.connect(Path(__file__).resolve().parent / "calc_imc.db")

sqlite3.connect("calc_imc.db")
nome = input("Qual seu nome? ")
peso = float(input("Qual seu peso (kg)? ").replace(",", "."))
altura = float(input("Qual sua altura (m)? ").replace(",", "."))
imc = peso / (altura ** 2)

conn.execute(
	"""CREATE TABLE IF NOT EXISTS calc_imc (
	nome TEXT, peso FLOAT, altura FLOAT, imc FLOAT
	)"""
)
conn.execute(
	"INSERT INTO calc_imc (nome, peso, altura, imc) VALUES (?, ?, ?, ?)",
	(nome, peso, altura, imc)
)

print("Seu IMC é: {:.2f}".format(imc))

conn.commit()
conn.close()
