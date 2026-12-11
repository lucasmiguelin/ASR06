module Demo
{
    interface Printer
    {
        string printString(string s);

        // novos metodos
        string toUpper(string s);      // devolve o texto em maiusculas
        int countWords(string s);      // devolve a quantidade de palavras do texto
        int sum(int a, int b);         // devolve a soma de dois inteiros
    }
}
