#!/usr/bin/env python3
"""
Solver Final para GSMG.IO Puzzle
Tentativa de resolver o blob AES final do SalPhaseion
"""

import hashlib
import base64
import subprocess
import os

def save_aes_blob(blob_content, filename):
    """Salva o blob AES em arquivo"""
    with open(filename, 'w') as f:
        f.write(blob_content)

def try_decrypt_aes(blob_file, password):
    """Tenta descriptografar um arquivo AES com uma senha"""
    sha256_pass = hashlib.sha256(password.encode()).hexdigest()
    
    try:
        cmd = f"openssl enc -aes-256-cbc -d -a -in {blob_file} -pass pass:{sha256_pass}"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=5)
        
        if result.returncode == 0 and len(result.stdout) > 0:
            # Verifica se a saída contém caracteres legíveis
            if any(c.isprintable() for c in result.stdout):
                return True, result.stdout
    except:
        pass
    
    return False, None

def main():
    print("="*60)
    print("SOLVER FINAL - GSMG.IO 5 BTC PUZZLE")
    print("="*60)
    
    # O blob AES final do SalPhaseion
    aes_blob = """U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9z
QvX0t8v3jPB4okpspxebRi6sE1BMl5HI8Rku+KejUqTvdWOX6nQjSpepXwGuN/jJ"""
    
    # Salva o blob em arquivo temporário
    blob_file = "/tmp/salphaseion_final.txt"
    save_aes_blob(aes_blob.replace("\n", ""), blob_file)
    
    print(f"\n📁 Blob AES salvo em: {blob_file}")
    print(f"📏 Tamanho: {len(aes_blob.replace('\n', ''))} caracteres")
    
    # Lista completa de possíveis senhas baseadas em todas as descobertas
    passwords = [
        # Descobertas do SalPhaseion
        "matrixsumlist",
        "enter",
        "matrixsumlistenter",
        "entermatrixsumlist",
        "lastwordsbeforearchichoice",
        "thispassword",
        
        # Combinações das descobertas
        "matrixsumlistlastwordsbeforearchichoice",
        "matrixsumlistthispassword",
        "enterlastwordsbeforearchichoice",
        "enterthispassword",
        "lastwordsbeforearchichoicethispassword",
        "thispasswordlastwordsbeforearchichoice",
        
        # Com "shabef" (sha256) prefix/suffix
        "sha256matrixsumlist",
        "matrixsumlistsha256",
        "sha256enter",
        "entersha256",
        "shabefmatrixsumlist",
        "matrixsumlistshabef",
        
        # Outras combinações importantes
        "matrixsumlistentermatrixsumlist",
        "entermatrixsumlistenter",
        "sha256anstoo",
        "shabefanstoo",
        
        # Baseado na mensagem final
        "halfandbetterhalf",
        "5btc",
        "gsmgio5btcpuzzle"
    ]
    
    print(f"\n🔑 Testando {len(passwords)} possíveis senhas...")
    print("-" * 40)
    
    found = False
    for i, password in enumerate(passwords, 1):
        print(f"[{i:02d}/{len(passwords):02d}] Tentando: {password:<40}", end="")
        
        success, decrypted = try_decrypt_aes(blob_file, password)
        
        if success:
            print("✅ SUCESSO!")
            print("\n" + "="*60)
            print("🎉 SENHA ENCONTRADA!")
            print("="*60)
            print(f"Senha: {password}")
            print(f"SHA256: {hashlib.sha256(password.encode()).hexdigest()}")
            print("\nTexto descriptografado:")
            print("-"*40)
            print(decrypted)
            print("-"*40)
            found = True
            break
        else:
            print("❌")
    
    if not found:
        print("\n" + "="*60)
        print("❓ RESULTADO")
        print("="*60)
        print("Nenhuma das senhas testadas funcionou.")
        print("\nPossíveis razões:")
        print("1. A senha correta pode ser uma combinação diferente")
        print("2. Pode haver mais elementos não descobertos no puzzle")
        print("3. O blob pode estar corrompido ou incompleto")
        print("\nSugestões:")
        print("- Revisar todas as fases em busca de dicas perdidas")
        print("- Analisar as imagens com ferramentas de esteganografia")
        print("- Verificar se há atualizações da comunidade")
    
    # Resumo das descobertas importantes
    print("\n" + "="*60)
    print("📊 RESUMO DAS DESCOBERTAS")
    print("="*60)
    
    discoveries = {
        "Fase 1": "gsmg.io/theseedisplanted",
        "Fase 2": "Senha: causality",
        "Fase 3": "Concatenação múltipla com SHA256",
        "SalPhaseion ABBA1": "matrixsumlist",
        "SalPhaseion ABBA2": "enter",
        "Segmento 1": "lastwordsbeforearchichoice",
        "Segmento 2": "thispassword",
        "VIC Cipher": "Chaves pertencem a 'half and better half'",
        "Genesis Block": "The Times 03/Jan/2009 Chancellor..."
    }
    
    for key, value in discoveries.items():
        print(f"• {key}: {value}")
    
    print("\n" + "="*60)
    print("💡 ANÁLISE FINAL")
    print("="*60)
    print("""
O puzzle GSMG.IO é uma obra-prima de criptografia que combina:

1. **Referências Culturais**: Matrix, Bitcoin, criptografia clássica
2. **Múltiplas Camadas**: Cada fase revela a próxima
3. **Técnicas Diversas**: Binário, AES, SHA256, VIC cipher, etc.

A mensagem final do VIC cipher sugere que as chaves privadas
pertencem a "half and better half" e precisam de fundos para viver,
possivelmente indicando um propósito beneficente.

O fato do puzzle ainda não ter sido resolvido após anos indica
que pode haver elementos ainda não descobertos ou que a solução
final requer uma insight específico que ainda não foi alcançado.
    """)

if __name__ == "__main__":
    main()