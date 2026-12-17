import urllib.error
import urllib.request


def verificar_site(url, timeout=5):
  req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
  try:
    with urllib.request.urlopen(req, timeout=timeout) as site:
      return {
          'url': url,
          'no_ar': True,
          'status': site.status,
          'mensagem': 'OK',
      }
  except urllib.error.HTTPError as erro:
    return {
        'url': url,
        'no_ar': False,
        'status': erro.code,
        'mensagem': f'Erro HTTP: {erro.reason}',
    }
  except urllib.error.URLError as erro:
    return {
        'url': url,
        'no_ar': False,
        'status': None,
        'mensagem': f'Falha de conexão: {erro.reason}',
    }
  except Exception as erro:
    return {
        'url': url,
        'no_ar': False,
        'status': None,
        'mensagem': f'Erro inesperado: {erro}',
    }