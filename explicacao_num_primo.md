# Explicação da Função is_prime

## Código

```python
def is_prime(n):
    """
    Verifica se um número é primo.

    Args:
        n (int): O número a ser verificado.

    Returns:
        bool: True se o número for primo, False caso contrário.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
```

## Explicação Linha por Linha

1. `def is_prime(n):` - Define a função chamada `is_prime` que recebe um parâmetro `n`.

2. `"""` - Início da docstring (documentação da função).

3. `Verifica se um número é primo.` - Descrição da função.

4. `Args:` - Seção dos argumentos.

5. `n (int): O número a ser verificado.` - Descrição do parâmetro `n`.

6. `Returns:` - Seção do retorno.

7. `bool: True se o número for primo, False caso contrário.` - Descrição do retorno.

8. `"""` - Fim da docstring.

9. `if n <= 1:` - Verifica se `n` é menor ou igual a 1.

10. `return False` - Se sim, retorna `False`, pois números <=1 não são primos.

11. `if n <= 3:` - Verifica se `n` é menor ou igual a 3.

12. `return True` - Se sim, retorna `True`, pois 2 e 3 são primos.

13. `if n % 2 == 0 or n % 3 == 0:` - Verifica se `n` é divisível por 2 ou 3.

14. `return False` - Se sim, retorna `False`, pois não é primo.

15. `i = 5` - Inicializa `i` com 5.

16. `while i * i <= n:` - Loop enquanto `i` ao quadrado for menor ou igual a `n`.

17. `if n % i == 0 or n % (i + 2) == 0:` - Verifica se `n` é divisível por `i` ou `i+2`.

18. `return False` - Se sim, retorna `False`.

19. `i += 6` - Incrementa `i` por 6.

20. `return True` - Se passou por tudo, retorna `True`, é primo.