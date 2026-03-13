'''
Aula 01 - Exercício prático análise de complexidade
Submeter o código em arquivo .c/.py/.java. O nome do arquivo deve ser o

nome_sobrenome_aula1Pratico

Submeter o tempo de execução e a análise de complexidade num arquivo pdf. O nome do arquivo deve

ser o nome_sobrenome_aula1Pratico

____________________________________________________________

1) (1,0) 
- Proponha um algoritmo recursivo para determinar se um número é primo ou não. 
- Proponha um algoritmo iterativo para o mesmo fim.

a) Execute ambas as funções para encontrar o maior número primo num vetor
aleatório de 100.000 elementos (use o mesmo vetor em ambos os códigos).
b) Verifique qual dos dois executou mais rápido (use uma time() function).
c) Faça a análise de complexidade de tempo de ambos os algoritmos.

'''

'''
Condições para que um número seja primo:

- Ser um número natural > 1
- Total de divisores naturais == 2: Por 1 e por ele mesmo

Observações:

- Com exceção do número 2, todos os pares não atendem as restrições acima.

'''

'''
Conjunto dos naturais [ℕ] (observar sobre * quando requer números não nulos):

- Inteiro
- Não negativo: Req implementado

'''

import unittest

# Check if Natural or not: T(n) = O(1)
def a_natural_number(value) -> bool:

    # operações: 1
    if value < 0: return False # ensuring if value is a non negative number

    # operações: 2
    return True if value % 1 == 0 else False # ensuring if value is a integer number

def simplified_square_root(value: int) -> int:

    return int(value ** 0.5)

# Check if a prime or not
def prime_or_not(value) -> bool:

    # operações: 1
    if not a_natural_number(value): return False # ensuring if value is a valid natural number

    # operações: 1
    if value <= 1: return False # ensuring that one of the conditional rules for a natural number is considered a prime number

    if value == 2: return True # only even natural prime number
    
    if value % 2 == 0: return False # any positive natural and even number bigger than 2 are not a prime number

    for any_div in range (3, simplified_square_root(value) + 1, 2):
        
        # loop(a, b, c)
        # a -> Starts with 3 'cause we've discarded all lower values than 3
        # b -> goes up to int(sqrt(value)) + 1, since divisors only need to be tested up to sqrt(value)
        # c -> increments by 2 to test only odd divisors

        if value % any_div == 0:

            return False

    return True # primal number


def iteractive_way(value):

    pass

# Recursive

def recursive_way(arg):
    pass

# unit tests to validate my functions
class a_natural_number_testcase(unittest.TestCase):

    def test_positive_values(self):

        self.assertTrue(a_natural_number(0))
        self.assertTrue(a_natural_number(1))
        self.assertTrue(a_natural_number(2))

    def test_negative_values(self):

        self.assertFalse(a_natural_number(-1))
        self.assertFalse(a_natural_number(-2))
        self.assertFalse(a_natural_number(-3))

    def test_q_group_values(self):

        self.assertFalse(a_natural_number(3.14))
        self.assertFalse(a_natural_number(1.01))
        self.assertFalse(a_natural_number(2.10))
        self.assertFalse(a_natural_number(10.00000000001))
        
    def test_prime_or_not(self):

        self.assertFalse(prime_or_not(-1))
        self.assertFalse(prime_or_not(-1.4))
        self.assertFalse(prime_or_not(0))
        self.assertFalse(prime_or_not(1))
        self.assertTrue(prime_or_not(2))
        self.assertFalse(prime_or_not(5.01))
        self.assertFalse(prime_or_not(4))
        
    def test_square_root(self):

        self.assertEqual(simplified_square_root(49), 7)
        
    def test_prime_or_not(self):
        
        self.assertTrue(prime_or_not(2))
        self.assertTrue(prime_or_not(3))
        self.assertFalse(prime_or_not(4))
        self.assertTrue(prime_or_not(5))

def main():

    pass

if __name__ == "__main__":
    
    ''' IMPORTANTE: para acelerar meu algoritmo, 
    ordenar de forma decrescente os valores e tratar o 
    primeiro caso de numero primo como o maior numero
    '''
    
    unittest.main()
    
    #main()