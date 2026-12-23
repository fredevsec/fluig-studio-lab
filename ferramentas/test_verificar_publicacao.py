"""Casos que devem passar e casos de abuso que devem ser recusados."""
import io
import unittest
import zipfile

from verificar_publicacao import examinar, regras

P = regras(['Cliente Secreto'])


def motivos(nome, dados):
    return {m for _, m in examinar(nome, dados, P)}


def pacote(nome, dados):
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w') as z:
        z.writestr(nome, dados)
    return b.getvalue()


class Publicacao(unittest.TestCase):
    def test_aceita_conteudo_ficticio(self):
        self.assertEqual(motivos('a.md', b'teste@example.invalid usa $HOME/FluigDev'), set())

    def test_recusa_dados_sensiveis(self):
        for esperado, dados in {
            'token conhecido': b'gh' + b'p_' + b'a' * 36,
            'chave privada': b'-----BEGIN RSA ' + b'PRIVATE KEY-----',
            'credencial literal': b'senha' + b' = "abcd1234"',
            'e-mail': b'pessoa@' + b'empresa.com.br',
            'CPF ou CNPJ': b'123.456.' + b'789-09',
            'IP interno': b'192.168.' + b'0.10',
            'caminho de usuario': b'C:' + b'\\Users\\fulano',
            'termo privado': b'projeto do CLIENTE SECRETO',
        }.items():
            with self.subTest(esperado):
                self.assertIn(esperado, motivos('a.txt', dados))

    def test_recusa_dentro_de_zip_aninhado(self):
        interno = pacote('b.txt', b'cliente secreto')
        self.assertIn('termo privado', motivos('x.zip', pacote('y.zip', interno)))

    def test_recusa_arquivos_proibidos(self):
        for nome in ('.env', 'AGENTS.local.md', 'fluig-knowledge/sources/a.blob', 'lib/x.jar', 'a/workspace-luna/b'):
            with self.subTest(nome):
                self.assertTrue(motivos(nome, b''))

    def test_recusa_formas_codificadas(self):
        self.assertIn('termo privado', motivos('a.txt', 'Cliente Secreto'.encode('utf-16')))
        self.assertIn('termo privado', motivos('a.html', b'Cliente&#32;Secreto'))
        self.assertIn('termo privado', motivos('a.docx', pacote('word/document.xml', b'Cliente Secreto')))
        self.assertIn('credencial em XML', motivos('a.xml', b'<sen' + b'ha>abcd1234</senha>'))

    def test_zip_ilegivel_falha_fechado(self):
        self.assertIn('ZIP ilegível', motivos('x.zip', b'nada'))

    def test_termo_numerico_ignora_hash(self):
        p = regras(['98765'])
        self.assertFalse(examinar('a', b'sha ab98765cd', p))
        self.assertTrue(examinar('a', b'grupo 98765;', p))

    def test_nao_revela_o_valor(self):
        self.assertNotIn('Secreto', str(examinar('a.txt', b'Cliente Secreto', P)))


if __name__ == '__main__':
    unittest.main()
