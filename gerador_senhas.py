import secrets
import string
import argparse


def gerar_senha(
        tamanho: int = 16,
        maiusculas: bool = True,
        minusculas: bool = True,
        numeros:bool = True,
        simbolos: bool= True,
) -> str:
    """Gera uma senha segura com base nos parâmetros fornecidos."""

    alfabeto= ""
    obrigatorios = []

    if maiusculas:
        alfabeto += string.ascii_uppercase
        obrigatorios.append(secrets.choice(string.ascii_uppercase))
    if minusculas: 
        alfabeto+= string.ascii_lowercase
        obrigatorios.append(secrets.choice(string.ascii_lowercase))
    if numeros: 
        alfabeto += string.digits
        obrigatorios.append(secrets.choice(string.digits))
    if simbolos:
        simbolos_set = "!@#$%^&*()-_=+[]{}|;:,.<>?" 
        alfabeto += simbolos_set
        obrigatorios.append(secrets.choice(simbolos_set))

    if not alfabeto: 
        raise ValueError("Selecione pelo menos um tipo caracter.")
        
    if tamanho < len(obrigatorios):
        raise ValueError(
            f"Tamanho mínimo para as opções selecionadas é {len(obrigatorios)}."
        )
        
    # Preenche o restante aleatoriamente
    restante = [secrets.choice(alfabeto) for _ in range(tamanho - len(obrigatorios))]

    # Embaralha para não ter padrão previsível
    senha_lista = obrigatorios + restante
    secrets.SystemRandom().shuffle(senha_lista)

    return "".join(senha_lista)
    

def avaliar_forca(senha: str) -> tuple[str, str]:
    """Retorna (nivel, descrição) da forca da senha."""
    pontos = 0
    if any (c.isupper() for c in senha):
        pontos += 1
    if any (c.islower() for c in senha):
        pontos += 1
    if any (c.isdigit() for c in senha):
        pontos += 1
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in senha):
        pontos += 1

    if len (senha) >= 20:
        pontos += 2
    elif len (senha) >= 16:
        pontos += 1

    if pontos <=2:
        return"Fraca", "🔴"
    elif pontos <= 4:
        return"Média", "🟡"
    else: 
        return "Forte", "🟢"


def main():
    parser = argparse.ArgumentParser(
        description="Gerador de Senhas Seguro", 
        formatter_class=argparse.RawDescriptionHelpFormatter,epilog= """
Exemplos: 
    python gerador_senhas.py                        # senha padrão (16 chars)
    python gerador_senhas.py -t 24                  # 24 caracteres
    python gerador_senhas.py -t 12 --sem-simbolos   # sem símbolos
    python gerador_senhas.py -t 20 -q 5             # gerar 5 senhas
    python gerador_senhas.py --apenas-numeros -t 6  # PIN numérico
        """,
    )


    parser.add_argument(
        "-t", "--tamanho", type=int, default=16, help="Tamanho da senha (padrão:16)"
    )
    parser.add_argument (
        "-q","--quantidade",
        type=int,
        default=1,
        help="Quantidade de senhas a gerar (padrão: 1)",
    )
    parser.add_argument(
        "--sem-maiusculas", action="store_true", help="Excluir letras maiúsculas"
    )
    parser.add_argument(
        "--sem-minusculas", action="store_true", help="Excluir letras minúsculas"
    )
    parser.add_argument(
        "--sem-numeros", action="store_true", help="Excluir números"
    )
    parser.add_argument(
        "--sem-simbolos", action="store_true", help="Excluir símbolos especiais"
    )
    parser.add_argument(
        "--apenas-numeros", action="store_true", help="Gerar PIN numérico"
    )

    args = parser.parse_args()

    # Modo PIN numérico
    if args.apenas_numeros:
        maiusculas = minusculas = simbolos = False
        numeros = True
    else:
        maiusculas = not args.sem_maiusculas
        minusculas = not args.sem_minusculas
        numeros = not args.sem_numeros
        simbolos = not args.sem_simbolos
 
    print("\n🔐 Gerador de Senhas Seguro")
    print("=" * 40)
 
    for i in range(args.quantidade):
        try:
            senha = gerar_senha(
                tamanho=args.tamanho,
                maiusculas=maiusculas,
                minusculas=minusculas,
                numeros=numeros,
                simbolos=simbolos,
            )
            forca, icone = avaliar_forca(senha)
 
            if args.quantidade > 1:
                print(f"\n[{i+1}] {senha}")
            else:
                print(f"\nSenha gerada: {senha}")
 
            print(f"    Força: {icone} {forca}  |  Tamanho: {len(senha)} caracteres")
 
        except ValueError as e:
            print(f"Erro: {e}")
            return
 
    print("\n" + "=" * 40)
    print("💡 Dica: nunca compartilhe suas senhas!\n")
 
 
if __name__ == "__main__":
    main()


    