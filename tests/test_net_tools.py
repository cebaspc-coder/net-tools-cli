import unittest
from src.subnet_calc import calcular_subrede
from src.port_scanner import verificar_porta

class TestNetTools(unittest.TestCase):
    def test_calcular_subrede_valida(self):
        res = calcular_subrede("192.168.10.50/24")
        self.assertEqual(res["rede"], "192.168.10.0")
        self.assertEqual(res["broadcast"], "192.168.10.255")
        self.assertEqual(res["mascara"], "255.255.255.0")
        self.assertEqual(res["total_hosts"], 254)

    def test_calcular_subrede_invalida(self):
        with self.assertRaises(ValueError):
            calcular_subrede("999.999.1.1/24")

    def test_porta_fora_do_intervalo(self):
        with self.assertRaises(ValueError):
            verificar_porta("127.0.0.1", 70000)

if __name__ == "__main__":
    unittest.main()
