# Respostas Teóricas — Etapa 02

### 1. Diferença entre parâmetro e argumento

* **Parâmetro:** É o nome da variável definida na assinatura da função (`def`), que funciona como uma "caixa" à espera de receber um valor.
* **Argumento:** É o valor real passado para a função no momento em que ela é chamada.

```python
# 'n1' e 'n2' são PARÂMETROS
def soma(n1: int, n2: int) -> int:
    return n1 + n2

# 1 e 2 são ARGUMENTOS
soma(1, 2)          # Chamada posicional (a ordem importa)
soma(n2=2, n1=1)    # Chamada por palavra-chave / keyword (a ordem não importa)
```

---

### 2. Criação da lista por omissão mutável (`lst=[]`)

A lista por omissão é criada **uma única vez no momento em que a função é definida** (quando o Python lê o `def`), e não a cada chamada.

Como listas são objetos **mutáveis**, sempre que a função é chamada sem receber uma nova lista como argumento, o Python reutiliza e modifica a **mesma lista guardada na memória** desde a definição da função, fazendo com que os valores se acumulem entre chamadas.

---

### 3. Falha na linha `x = x + 1` com `x` global

Quando o Python analisa a função antes de a executar, ele vê uma atribuição (`x = ...`) lá dentro e classifica `x` automaticamente como uma **variável local** (âmbito **L** do LEGB), ignorando a variável `x` global.

Ao tentar calcular o lado direito (`x + 1`), a variável local `x` ainda não recebeu nenhum valor.

* **Exceção lançada:** `UnboundLocalError`
* **O que o Python diz:** `cannot access local variable 'x' where it is not associated with a value` (não é possível aceder à variável local `x` antes de lhe ser associado um valor).

---

### 4. O que `with open(...)` garante que `open()` + `close()` não garante

O gestor de contexto `with open(...)` garante que o ficheiro é **sempre fechado automaticamente** assim que o bloco termina — **mesmo que ocorra uma exceção (erro) a meio da leitura/escrita ou que exista um `return` dentro do bloco**.

Num `open()` seguido de `close()` manual, se ocorrer qualquer erro antes de o programa chegar à linha `f.close()`, o ficheiro permanece aberto na memória e pode ficar bloqueado ou corrompido.

---

### 5. Para que serve o bloco `else` de um `try`

O bloco `else` executa apenas quando **nenhuma exceção** ocorreu dentro do bloco `try`.

Coloca-se código no `else` (em vez de dentro do `try`) para **manter o `try` mínimo e isolar a origem dos erros**. Se colocarmos demasiadas linhas dentro do `try`, um `except ValueError:` pode apanhar acidentalmente um `ValueError` causado por outra linha posterior que não tinha relação com a conversão inicial, mascarando um bug real.

---

### 6. Exemplo concreto de bug escondido por `except Exception: pass`

No meu ficheiro `storage.py` (exercício 2.5/2.6), ao carregar o histórico de partidas do ficheiro JSON:

```python
# ❌ EXEMPLO PERIGOSO (esconde múltiplos bugs)
def load_history_bad(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return dat  # <-- Bug: erro de digitação (NameError: 'dat' não existe)
    except Exception:
        pass  # Engole tanto o JSONDecodeError quanto o NameError em silêncio!
```

Neste exemplo, o `except Exception: pass` esconderia **dois problemas graves**:
1. Um erro de programação (`NameError` por escrever `dat` em vez de `data`).
2. Um ficheiro `game_history.json` corrompido (`json.JSONDecodeError`), fazendo a função devolver `None` silenciosamente e rebentando o programa mais à frente com `TypeError` quando `calculate_stats(None)` tentasse fazer `len(None)`.

---

### 7. O papel de `if __name__ == "__main__":`

Cada módulo Python possui uma variável interna chamada `__name__`:
* Quando o ficheiro é **executado diretamente** (`python main.py`), `__name__` recebe o valor `"__main__"`.
* Quando o ficheiro é **importado por outro módulo** (`import game`), `__name__` recebe o nome do próprio ficheiro (`"game"`).

O bloco `if __name__ == "__main__":` garante que o código de execução direta (como menus, `input()` e `print()`) só corre quando o ficheiro é o programa principal. Sem ele, qualquer outro ficheiro que importasse o módulo executaria automaticamente todo o código de nível superior, disparando `input()` e `print()` indesejados durante o `import`.
