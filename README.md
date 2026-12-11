Before running, install the middleware and associated tools (on both machines):


## On Amazon Linux
```
sudo dnf install https://download.zeroc.com/ice/3.7/amzn2023/ice-repo-3.7.amzn2023.noarch.rpm
```

```
sudo dnf install python3-ice ice-compilers
```

## On Ubuntu
```
wget "https://download.zeroc.com/ice/3.8/ubuntu26.04/ice-repo-3.8_1.0.0_all.deb" -O ice-repo.deb
sudo dpkg -i ice-repo.deb
rm ice-repo.deb
sudo apt-get update
```
```
sudo apt-get install python3-zeroc-ice
```
```
sudo apt-get install zeroc-ice-compilers
```
Note: This code is exactly as in Example 3.21 of Maarten van Steen's book.

## Novos métodos

Além do `printString` original, a interface `Printer` (em `Printer.ice`) ganhou três métodos:

| Método                       | O que faz                          | Exemplo                                      |
|------------------------------|------------------------------------|----------------------------------------------|
| `string toUpper(string s)`   | devolve o texto em maiúsculas      | `toUpper("Hello World!")` → `HELLO WORLD!`   |
| `int countWords(string s)`   | conta as palavras do texto         | `countWords("Sistemas distribuidos com Ice")` → `4` |
| `int sum(int a, int b)`      | soma dois inteiros                 | `sum(20, 22)` → `42`                         |

Os métodos foram implementados nos servidores (`server.py` e `server2.py`) e chamados nos clientes
(`client.py` e `client2.py`).

O código da pasta `Demo/` foi gerado a partir de `Printer.ice` com o `slice2py` do **Ice 3.8**.
Ao alterar o `Printer.ice`, ou ao usar o Ice 3.7, gere o código de novo:

```
slice2py Printer.ice
```

## Como executar

Troque o IP `34.203.80.210` nos clientes pelo IP da máquina do servidor (ou `127.0.0.1` para testar localmente).

```
python3 server.py      # terminal 1
python3 client.py      # terminal 2
```

Saída do cliente:

```
Hello World!*
HELLO WORLD!
4
42
```

Para o exemplo com dois objetos no mesmo servidor, use `server2.py` e `client2.py`.
