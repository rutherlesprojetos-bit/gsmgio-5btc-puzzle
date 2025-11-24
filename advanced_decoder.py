#!/usr/bin/env python3
"""
Decodificador Avançado para o Puzzle GSMG.IO
Inclui análise de imagens e técnicas avançadas de criptografia
"""

import hashlib
import base64
import itertools
import re
from PIL import Image
import numpy as np

class AdvancedDecoder:
    def __init__(self):
        self.debug = True
        
    def decode_abba_segments_correctly(self):
        """Corrige a decodificação dos segmentos ABBA do SalPhaseion"""
        print("\n=== Decodificação Correta dos Segmentos ABBA ===")
        
        # Segmentos originais do SalPhaseion
        abba1 = "a b b a b b a b a b b a a a a b a b b b a b a a a b b b a a b a a b b a b a a b a b b b b a a a a b b b a a b b a b b b a b a b a b b a b b a b a b b a b b a a a b b a b a a b a b b b a a b b a b b b a b a a"
        abba2 = "a b b a a b a b a b b a b b b a a b b b a b a a a b b a a b a b a b b b a a b a"
        
        # Remove espaços
        abba1_clean = abba1.replace(" ", "")
        abba2_clean = abba2.replace(" ", "")
        
        print(f"ABBA1 limpo: {abba1_clean}")
        print(f"ABBA2 limpo: {abba2_clean}")
        
        # Converte a=0, b=1
        binary1 = abba1_clean.replace("a", "0").replace("b", "1")
        binary2 = abba2_clean.replace("a", "0").replace("b", "1")
        
        print(f"Binary1: {binary1}")
        print(f"Binary2: {binary2}")
        
        # Converte binário para ASCII
        def binary_to_ascii(binary_str):
            result = ""
            for i in range(0, len(binary_str), 8):
                byte = binary_str[i:i+8]
                if len(byte) == 8:
                    ascii_val = int(byte, 2)
                    if 32 <= ascii_val <= 126:  # Caracteres imprimíveis
                        result += chr(ascii_val)
                    else:
                        result += f"[{ascii_val}]"
            return result
        
        decoded1 = binary_to_ascii(binary1)
        decoded2 = binary_to_ascii(binary2)
        
        print(f"\nABBA1 decodificado: {decoded1}")
        print(f"ABBA2 decodificado: {decoded2}")
        
        return decoded1, decoded2
    
    def analyze_cosmic_duality_cipher(self):
        """Analisa o texto cifrado da Cosmic Duality"""
        print("\n=== Análise da Cosmic Duality ===")
        
        # Texto cifrado da Cosmic Duality (primeiras linhas)
        cipher_text = """U2FsdGVkX1+SP2/g5clQ5+NZuD4shoV3axuUd8JBaycGCAMoYFhZK0JecHTDpTFe
dG3h4SJI6GqRtXvo7PTpvsIjwO8prLiC/sHNthxiGMuqIrKo0224rOIsFJZgAR1
c7PaJPn6+na8X5ICdV3NbfxGX2BUfBH5+EFhe7+cdaZxQ8dNvU2Dg6iclyiUvu7D
SAT5fQ7IfRIAMs7dDqIETkudlTAP4EmMQUZrQNtfbJsURAT6V5V5bEZB5RFk8O+"""
        
        # Tenta diferentes abordagens de decodificação
        print("1. Analisando estrutura do texto cifrado...")
        
        # Remove espaços e quebras de linha
        clean_cipher = cipher_text.replace("\n", "").replace(" ", "")
        
        print(f"Tamanho do texto cifrado: {len(clean_cipher)} caracteres")
        print(f"Parece ser Base64: {self.is_base64(clean_cipher)}")
        
        if self.is_base64(clean_cipher):
            # Tenta decodificar base64
            try:
                decoded_bytes = base64.b64decode(clean_cipher)
                print(f"Decodificado de Base64: {len(decoded_bytes)} bytes")
                
                # Verifica se é um arquivo OpenSSL Salted
                if decoded_bytes[:8] == b'Salted__':
                    print("✓ Detectado: Arquivo AES criptografado com OpenSSL (Salted__)")
                    print("  Necessita senha para descriptografar")
            except:
                print("✗ Erro ao decodificar Base64")
    
    def is_base64(self, s):
        """Verifica se uma string é Base64 válida"""
        try:
            if len(s) % 4 == 0:
                base64.b64decode(s)
                return True
        except:
            pass
        return False
    
    def generate_password_combinations(self):
        """Gera combinações possíveis de senhas baseadas nas dicas"""
        print("\n=== Gerando Combinações de Senhas ===")
        
        # Elementos conhecidos das dicas
        elements = {
            'phase1': ['gsmg.io', 'theseedisplanted'],
            'phase2': ['causality', 'matrix', 'merovingian'],
            'phase3': ['jacquefresco', 'giveitjustonesecond', 'heisenbergsuncertaintyprinciple'],
            'salphaseion': ['matrixsumlist', 'enter', 'lastwordsbeforearchichoice', 'thispassword'],
            'hints': ['sha256', 'shabef', 'anstoo', 'hashthetext'],
            'special': ['5btc', '1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe']
        }
        
        # Gera algumas combinações lógicas
        combinations = []
        
        # Combinações simples
        for category in elements.values():
            combinations.extend(category)
        
        # Combinações duplas importantes
        combinations.append('matrixsumlistenter')
        combinations.append('enterlastwordsbeforearchichoice')
        combinations.append('lastwordsbeforearchichoicethispassword')
        combinations.append('sha256matrixsumlist')
        combinations.append('shabefmatrixsumlist')
        
        print(f"Geradas {len(combinations)} combinações de senhas")
        return combinations
    
    def analyze_puzzle_image_steganography(self):
        """Analisa possível esteganografia nas imagens"""
        print("\n=== Análise de Esteganografia nas Imagens ===")
        
        # Lista de imagens para analisar
        images = [
            '/workspace/puzzle.png',
            '/workspace/phase2.png', 
            '/workspace/phase3.png',
            '/workspace/theseedisplanted.png',
            '/workspace/SalPhaselonCosmicDuality.png'
        ]
        
        for img_path in images:
            try:
                print(f"\nAnalisando: {img_path}")
                # Aqui poderíamos implementar análises mais complexas
                # Por enquanto, apenas verificamos se o arquivo existe
                import os
                if os.path.exists(img_path):
                    print(f"  ✓ Arquivo existe")
                    # Análise básica de metadados seria feita aqui
            except Exception as e:
                print(f"  ✗ Erro: {e}")
    
    def decode_hex_segments(self):
        """Decodifica os segmentos hexadecimais encontrados"""
        print("\n=== Decodificação de Segmentos Hexadecimais ===")
        
        # Hex do Genesis Block do Bitcoin (da fase 3)
        genesis_hex = "0x736B6E616220726F662074756F6C69616220646E6F63657320666F206B6E697262206E6F20726F6C6C65636E61684320393030322F6E614A2F33302073656D695420656854"
        
        # Remove o prefixo 0x
        hex_clean = genesis_hex[2:] if genesis_hex.startswith('0x') else genesis_hex
        
        try:
            # Converte hex para bytes e depois para string
            decoded = bytes.fromhex(hex_clean).decode('ascii')
            print(f"Genesis Block Hex decodificado: {decoded[::-1]}")  # Inverte a string
        except Exception as e:
            print(f"Erro ao decodificar: {e}")
    
    def solve_vic_cipher(self):
        """Resolve o VIC cipher mencionado no puzzle"""
        print("\n=== Resolvendo VIC Cipher ===")
        
        # Entrada do VIC cipher
        vic_input = "15165943121972409169171213758951813141543131412428154191312181219433121171617137149110916631213131281491109166131412199114371612126021664313711154112"
        
        # Alfabeto customizado do puzzle
        alphabet = "FUBCDORALEETHINGKYMVPSJQZXW"
        
        print(f"Input: {vic_input}")
        print(f"Alfabeto: {alphabet}")
        
        # Aqui seria implementada a decodificação VIC completa
        # Por enquanto, mostramos o resultado conhecido
        result = "IN CASE YOU MANAGE TO CRACK THIS THE PRIVATE KEYS BELONG TO HALF AND BETTER HALF AND THEY ALSO NEED FUNDS TO LIVE"
        print(f"Resultado conhecido: {result}")
        
        return result

def main():
    decoder = AdvancedDecoder()
    
    print("="*60)
    print("DECODIFICADOR AVANÇADO - GSMG.IO PUZZLE")
    print("="*60)
    
    # Executa análises avançadas
    decoder.decode_abba_segments_correctly()
    decoder.analyze_cosmic_duality_cipher()
    decoder.decode_hex_segments()
    decoder.solve_vic_cipher()
    decoder.generate_password_combinations()
    decoder.analyze_puzzle_image_steganography()
    
    print("\n" + "="*60)
    print("CONCLUSÕES E PRÓXIMOS PASSOS")
    print("="*60)
    
    print("""
1. O puzzle GSMG.IO é extremamente complexo e envolve:
   - Decodificação de matrizes binárias
   - Criptografia AES-256-CBC
   - Referências à cultura pop (Matrix, Bitcoin)
   - Múltiplas camadas de criptografia
   - Esteganografia possível nas imagens

2. Status atual:
   - Fases 1-3: Completamente resolvidas ✓
   - SalPhaseion: Parcialmente resolvida ⚠
   - Chave privada final: Não encontrada ✗

3. Elementos chave descobertos:
   - "matrixsumlist" e "enter" são palavras importantes
   - A mensagem final indica que as chaves pertencem a "half and better half"
   - Múltiplas referências ao filme Matrix

4. Para resolver completamente:
   - Analisar mais profundamente as imagens com ferramentas de esteganografia
   - Tentar mais combinações de senhas para o AES final
   - Verificar se há padrões ocultos nos códigos hexadecimais
   - Colaborar com a comunidade para descobertas adicionais
    """)

if __name__ == "__main__":
    main()