'''
___________________________________________________________

UNIFESP 01/2026
PPGC-CC AAED (Lilian Berton)
Rafael Marques de Almeida
___________________________________________________________

01 Class - Practical Complexity Analysis

- Accepted options: [.c | .py | .java]
- Source Filename: name_surname_aula1Pratico
- Submit exec time and complexity analysis on .PDF file. 
- [PDF]Filename: name_surname_aula1Pratico

- Propose a recursive algorithm to determine whether a number is prime or not.
- Propose an iterative algorithm for the same purpose.
    - Execute both functions to find the largest prime number in a random vector of 
    100,000 elements (use the same vector in both codes).
    - Determine which of the two executed faster (use a time() function).
    - Perform a time complexity analysis of both algorithms.
___________________________________________________________

A prime number satisfies the following restrictions:

- Symbols: [P | # (represents the primorial of a number / product of all prime numbers less than or equal to a given number)]
- Neeed to be a natural number, bigger than 1
- The total number of natural number divisors must equal 2.
- With the exception of number 2, all pairs do not meet the above restrictions.
- Set of natural numbers [ℕ] (note that when * appears with ℕ, as in ℕ*, it requires numbers other than zero)
    - INT
    - Non-negative
___________________________________________________________

'''

import unittest, numpy as np

def a_natural_number(value: int | float) -> bool:

    """
    * validate if value is a natural number or not
    
    Args:
        value (int | float)

    Returns:
        bool: True if value is a natural number, otherwise returns False.

    Raises:
        ValueError: If value is a not valid number.

    Complexity:
        Time:
        Space:

    """

    if not isinstance(value, (int, float)): raise ValueError(f"Invalid entry: {type(value).__name__}. Expected a number.")

    return value >= 0 and value % 1 == 0 # refuse a non negative number and ensures if value is an integer number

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

def v_sample_builder() -> list:

    # 25,000 Natural numbers
    naturals = np.random.randint(1, 1000000, 25000)
    print(naturals)
    
    # 25,000 Rationals by dividing two integers
    p = np.random.randint(1, 1000, 25000)
    q = np.random.randint(1, 1000, 25000)
    rationals = p / q
    
    # 25,000 Irrationals using roots of non-perfect squares or math constants
    irrationals = np.sqrt(np.random.choice([2, 3, 5, 7, 11], 25000)) * np.random.random(25000)
    
    # 25,000 general Real numbers (floats)
    reals = np.random.uniform(-1000, 1000, 25000)
    
    # Combine all parts
    v_sample = np.concatenate([naturals, rationals, irrationals, reals])

    # Shuffle to mix the types
    np.random.shuffle(v_sample)

    print(f"Vector Length: {len(v_sample)}")
    print(f"Sample values: {v_sample[:10]}")

    return list(v_sample)[:] # change v_sample type then make a copy  

def reverse_sort_for_v_sample_builder():
    
    v_sample = v_sample_builder()
    #v_sample = np.sort(v_sample)[::-1] # use this sort descending order if v_sample <class 'numpy.ndarray'>

    v_sample.sort(reverse=True) # descending order
    
    return v_sample

# Iteractive Way
def iteractive_way() -> None:
    
    v_sample = v_sample_builder()

    for value in v_sample:

        if prime_or_not(value):

            print(value, prime_or_not(value))
            break

# Recursive Way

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
        self.assertTrue(prime_or_not(713279))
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

    iteractive_way()

if __name__ == "__main__":
    
    ''' IMPORTANTE: para acelerar meu algoritmo, 
    ordenar de forma decrescente os valores e tratar o 
    primeiro caso de numero primo como o maior numero
    '''

    unittest.main()
    
    main()