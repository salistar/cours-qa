import unittest
from decimal import Decimal
from api.serveur import calculer_frais

CAS = [
    ("sara", "1000.00", "0.00"),   # à la frontière
    ("sara", "1000.01", "1.50"),   # juste au-dessus
    ("lina", "1000.01", "0.00"),   # cliente premium
]


class TestFrais(unittest.TestCase):
    def test_frais(self):
        for client, montant, attendu in CAS:
            with self.subTest(client=client, montant=montant):
                frais = calculer_frais(client, Decimal(montant))
                self.assertEqual(frais, Decimal(attendu))
