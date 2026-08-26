from analyzer import analyzer

events = [
    {
        "ip": "10.0.0.1",
        "port": 22,
        "status": "allowed",
        "protocol": "SSH"
    },
    {
        "ip": "10.0.0.2",
        "port": 443,
        "status": "blocked",
        "protocol": "HTTPS"
    },
    {
        "ip": "10.0.0.1",
        "port": 22,
        "status": "blocked",
        "protocol": "SSH"
    },
    {
        "ip": "192.168.1.10",
        "port": 80,
        "status": "allowed",
        "protocol": "HTTP"
    },
    {
        "ip": "10.0.0.3",
        "port": 443,
        "status": "blocked",
        "protocol": "HTTPS"
    },
    {
        "ip": "192.168.1.10",
        "port": 80,
        "status": "allowed",
        "protocol": "HTTP"
    }
]

#bloco de execução via CLI

if __name__ == "__main__":
    print("[*] Processando logs de segurança...")

    #execução da analise
    relatorio = analyzer(events)

    #exibe o resultado formatado no terminal
    print("\n=== RESUMO DA ANÁLISE DE REDE ===")
    for chave, valor in relatorio.items():
        print(f"{chave}: {valor}")