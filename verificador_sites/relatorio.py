from datetime import datetime


def gerar_relatorio(resultados, arquivo_saida='relatorio_sites.txt'):
  data_hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
  linhas = [
      f'=== RELATÓRIO DE STATUS ({data_hora}) ===',
      '',
  ]

  for item in resultados:
    situacao = 'NO AR' if item['no_ar'] else 'FORA DO AR'
    codigo = f" | Código: {item['status']}" if item['status'] else ''
    linha = f"[{situacao}] {item['url']}{codigo} - {item['mensagem']}"
    linhas.append(linha)

  # Junta tudo com quebras de linha
  texto_final = '\n'.join(linhas)

  # 1. Exibe no terminal
  print(texto_final)

  # 2. Salva no arquivo
  with open(arquivo_saida, 'w', encoding='utf-8') as arquivo:
    arquivo.write(texto_final + '\n')

  print(f'\nRelatório salvo com sucesso em: {arquivo_saida}')