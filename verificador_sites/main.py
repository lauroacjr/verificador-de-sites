from relatorio import gerar_relatorio
from sites import LISTA_DE_SITES
from verificador import verificar_site


def main():
  resultados = []

  print('Iniciando verificação dos sites...\n')
  for url in LISTA_DE_SITES:
    resultado = verificar_site(url)
    resultados.append(resultado)

  gerar_relatorio(resultados)


if __name__ == '__main__':
  main()
