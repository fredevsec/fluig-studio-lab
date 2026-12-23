import json
from pathlib import Path
import unittest
from processo import analisar

BASE = Path(__file__).parent
MODELO = b"""<XMI><Diagram version="0.14"/><BpmnStartEvent id="inicio"/>
<BpmnProcess id="compras" version="5"/>
<BpmnTask id="servico" scriptFileName="servico.js" attachedEvents="erro"/>
<BpmnIntermediateEvent id="erro" parentTask="servico"/>
<BpmnEndEvent id="fim"/><BpmnAnnotation id="nota"/>
<SequenceFlow id="a" sourceRef="inicio" targetRef="servico"/>
<SequenceFlow id="b" sourceRef="servico" targetRef="fim"/>
<SequenceFlow id="c" sourceRef="erro" targetRef="servico"/>
<SequenceFlow id="d" sourceRef="nota" targetRef="inicio"/></XMI>"""

class TesteDiagrama(unittest.TestCase):
    def test_grafico_separado(self):
        a=analisar(MODELO,{'servico.js'})
        self.assertEqual(a['versao'],'5')
        self.assertEqual(a['anotacoes'],[['nota','inicio']])
        self.assertEqual(len(a['transicoes']),3)
        self.assertEqual(a['eventos_anexados'],[['servico','erro']])
        self.assertFalse(a['alertas'])

    def test_ausencia_script(self):
        self.assertIn('servico.js',analisar(MODELO,set())['alertas'][0])

    def test_destino_ausente(self):
        a=analisar(MODELO.replace(b'targetRef="fim"',b'targetRef="X"'))
        self.assertTrue(any('Referência ausente' in x for x in a['alertas']))
        self.assertTrue(any('até o fim' in x for x in a['alertas']))

    def test_pai_invalido(self):
        a=analisar(MODELO.replace(b'parentTask="servico"',b'parentTask="X"'))
        self.assertTrue(any('pai ausente' in x for x in a['alertas']))

    def test_outro_formato(self):
        with self.assertRaises(ValueError):
            analisar(b'<fluxo/>')

    def test_inventario(self):
        exemplos=json.loads((BASE/'inventario.json').read_text(encoding='utf8'))
        self.assertEqual(len(exemplos),15)
        self.assertFalse(any(x['alertas'] for x in exemplos))
        compra=next(x for x in exemplos if x['processo']=='solicitacao_compra')
        self.assertIn(['servicetask18','intermediateerror19'],compra['eventos_anexados'])
        self.assertIn(['task20','servicetask18'],compra['transicoes'])

if __name__=='__main__':
    unittest.main()
