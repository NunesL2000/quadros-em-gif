from principal import criar
from PIL import Image
import tempfile, unittest
from pathlib import Path
import subprocess, sys
from unittest.mock import patch

class Teste(unittest.TestCase):

    def test_gif(self):
        with tempfile.TemporaryDirectory() as d:
            a = Path(d) / 'a.png'
            b = Path(d) / 'b.png'
            c = Path(d) / 'c.png'
            out = Path(d) / 'x.gif'
            Image.new('RGB', (10, 10), 'red').save(a)
            Image.new('RGB', (10, 10), 'blue').save(b)
            Image.new('RGB', (2, 2)).save(c)
            criar([a, b], out, 200)
            antes = out.read_bytes()
            with self.assertRaises(FileExistsError):
                criar([a, b], out, 200)
            self.assertEqual(out.read_bytes(), antes)
            with Image.open(out) as im:
                self.assertEqual(im.n_frames, 2)
                self.assertEqual(im.info['duration'], 200)
            for entradas, dur in [([], 200), ([a, b], 0), ([a, c], 200)]:
                with self.assertRaises(ValueError):
                    criar(entradas, out, dur)
            with self.assertRaises(OSError):
                criar([Path(d) / 'no.png'], out)
            falha = Path(d) / 'sob-falha.gif'
            original = a.read_bytes()
            with patch('saida_segura.os.fsync', side_effect=OSError('Falha fictícia de sincronização')):
                with self.assertRaises(OSError):
                    criar([a, b], falha)
            self.assertFalse(falha.exists())
            self.assertEqual(a.read_bytes(), original)
            self.assertFalse(list(Path(d).glob('.contribuidor-imagem-*.tmp')))

    def test_recusas_cli(self):
        with tempfile.TemporaryDirectory() as d:
            pasta = Path(d)
            Image.new('RGB', (5, 5), 'red').save(pasta / 'a.png')
            Image.new('RGB', (8, 8), 'blue').save(pasta / 'b.png')
            (pasta / 'erro.png').write_bytes(b'invalido')
            (pasta / 'existente.gif').write_bytes(b'original')
            for args in [('novo.gif', 'a.png', 'b.png'), ('novo.gif', 'erro.png'),
                         ('novo.gif', 'ausente.png'), ('existente.gif', 'a.png'),
                         ('novo.gif', 'a.png', '--repeticoes', '65536')]:
                with self.subTest(args=args):
                    r = subprocess.run([sys.executable, Path(__file__).with_name('principal.py').resolve(), *args],
                                       cwd=pasta, capture_output=True)
                    self.assertNotEqual(r.returncode, 0)
                    self.assertIn(b'Erro:', r.stderr)
                    self.assertNotIn(b'Traceback', r.stderr)
                    self.assertFalse((pasta / 'novo.gif').exists())
                    self.assertEqual((pasta / 'existente.gif').read_bytes(), b'original')
if __name__ == '__main__':
    unittest.main()
