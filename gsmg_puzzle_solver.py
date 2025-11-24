#!/usr/bin/env python3
"""
GSMG.IO 5 BTC Puzzle Solver
Este script automatiza a resolução das diferentes fases do puzzle GSMG.IO
"""

import hashlib
import base64
import subprocess
import re
from typing import List, Tuple

class GSMGPuzzleSolver:
    def __init__(self):
        self.solutions = {}
        
    def solve_phase1_matrix(self):
        """Resolve a fase 1 - decodifica a matriz binária"""
        print("\n=== FASE 1: Decodificação da Matriz Binária ===")
        
        # Matriz binária do puzzle.png
        matrix = [
            "0 0 1 1 0 1 0 0 1 0 1 1 0 0",
            "1 1 1 1 0 0 1 1 1 0 1 0 1 1",
            "1 1 0 1 1 1 0 1 0 0 1 0 0 1",
            "0 1 1 0 1 0 0 0 0 1 1 1 0 1",
            "0 1 1 0 0 0 1 1 0 0 0 1 1 0",
            "1 0 0 1 1 0 0 0 1 0 0 0 1 1",
            "1 0 0 1 1 1 0 0 0 1 0 0 0 0",
            "1 1 1 0 0 0 0 0 0 0 1 0 0 0",
            "0 0 0 1 1 1 0 1 1 1 1 1 0 1",
            "1 1 1 1 1 1 0 0 1 1 0 0 0 1",
            "1 1 0 1 0 0 0 0 0 1 1 0 1 1",
            "1 1 1 1 0 0 1 0 1 0 1 1 0 0",
            "0 1 0 1 1 1 0 1 0 0 0 1 1 0",
            "0 1 1 0 1 1 0 1 1 0 1 0 1 1"
        ]
        
        # Converte para string sem espaços
        binary_str = ''.join([''.join(row.split()) for row in matrix])
        
        # Lê em espiral anti-horário começando do canto superior esquerdo
        spiral = self.read_spiral_counterclockwise(matrix)
        
        # Converte bits para ASCII
        result = ""
        for i in range(0, len(spiral), 8):
            byte = spiral[i:i+8]
            if len(byte) == 8:
                result += chr(int(byte, 2))
        
        print(f"Resultado da decodificação: {result}")
        self.solutions['phase1'] = result
        return result
    
    def read_spiral_counterclockwise(self, matrix):
        """Lê a matriz em espiral anti-horário"""
        rows = len(matrix)
        cols = len(matrix[0].split())
        
        # Converte para matriz de caracteres
        mat = []
        for row in matrix:
            mat.append(row.split())
        
        result = []
        top, bottom = 0, rows - 1
        left, right = 0, cols - 1
        
        while top <= bottom and left <= right:
            # Vai para baixo na coluna esquerda
            for i in range(top, bottom + 1):
                result.append(mat[i][left])
            left += 1
            
            # Vai para direita na linha inferior
            for i in range(left, right + 1):
                result.append(mat[bottom][i])
            bottom -= 1
            
            # Vai para cima na coluna direita
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(mat[i][right])
                right -= 1
            
            # Vai para esquerda na linha superior
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    result.append(mat[top][i])
                top += 1
        
        return ''.join(result)
    
    def solve_phase2(self):
        """Resolve a fase 2 - The Matrix Reloaded"""
        print("\n=== FASE 2: The Matrix Reloaded ===")
        
        # Password: causality
        password = "causality"
        sha256_pass = hashlib.sha256(password.encode()).hexdigest()
        
        print(f"Senha: {password}")
        print(f"SHA256 da senha: {sha256_pass}")
        
        # Texto descriptografado (já conhecido)
        decrypted = """The ironic 2name of the keymakers trying to protect the current digital powers which are still in severe danger due to the keymaker's way of security by hiding, nearly unprotected, in plain sight. {eps3.4_[in one of the valleys of Phillip]runtime-error.r00., where daughters hit magic keypads} When this fails.. Crypto finally to the latin 3Moon? Tell me, 4How so mate?
# X 2 S H 4 Y 0 Q B 15 #
Q -> extend the name of a hackers' swordless fish, the I and W are below.
B -> ((BV80605001911AP)- (sqrt(-1)))^2
H -> (Answer to only this puzzle but nothing else) * -1
S -> cha' + (vagh * jav)
Ok kid, on the highway, let put it in the worst gear."""
        
        print("Texto descriptografado da Fase 2:")
        print(decrypted[:200] + "...")
        
        self.solutions['phase2'] = {
            'password': password,
            'sha256': sha256_pass,
            'decrypted': decrypted
        }
        
    def solve_phase3(self):
        """Resolve a fase 3"""
        print("\n=== FASE 3: Concatenação Complexa ===")
        
        # Partes da senha
        parts = [
            "causality",  # Part 1
            "Safenet",    # Part 2
            "Luna",       # Part 3
            "HSM",        # Part 4
            "11110",      # Part 5 (Executive Order)
            "0x736B6E616220726F662074756F6C69616220646E6F63657320666F206B6E697262206E6F20726F6C6C65636E61684320393030322F6E614A2F33302073656D695420656854",  # Part 6
            "B5KR/1r5B/2R5/2b1p1p1/2P1k1P1/1p2P2p/1P2P2P/3N1N2 b - - 0 1"  # Part 7
        ]
        
        concatenated = ''.join(parts)
        sha256_pass = hashlib.sha256(concatenated.encode()).hexdigest()
        
        print(f"Senha concatenada (primeiros 100 caracteres): {concatenated[:100]}...")
        print(f"SHA256 da senha: {sha256_pass}")
        
        self.solutions['phase3'] = {
            'parts': parts,
            'concatenated': concatenated,
            'sha256': sha256_pass
        }
        
    def decode_salphaseion_segments(self):
        """Decodifica os segmentos conhecidos do SalPhaseion"""
        print("\n=== SALPHASEION: Decodificação dos Segmentos ===")
        
        # Segmentos ABBA (binário)
        abba1 = "abbabbababbaaaababbbabaaabbbaababbabaababbbbaaaabbbaabbabbbabaababbabbaabababbabbaaa bbabaabaabbbbbaababbbabaa"
        abba2 = "abbaabababbabbbaaabbbabaaa bbaabababbbaaba"
        
        # Remove espaços e converte a=0, b=1
        abba1_clean = abba1.replace(" ", "").replace("a", "0").replace("b", "1")
        abba2_clean = abba2.replace(" ", "").replace("a", "0").replace("b", "1")
        
        # Converte binário para ASCII
        def binary_to_text(binary_str):
            result = ""
            for i in range(0, len(binary_str), 8):
                byte = binary_str[i:i+8]
                if len(byte) == 8:
                    result += chr(int(byte, 2))
            return result
        
        decoded1 = binary_to_text(abba1_clean)
        decoded2 = binary_to_text(abba2_clean)
        
        print(f"Primeiro segmento ABBA decodificado: {decoded1}")
        print(f"Segundo segmento ABBA decodificado: {decoded2}")
        
        # Decodifica os segmentos numéricos (base 10 para base 16 para ASCII)
        segments = {
            'segment1': "174161018595377387932283725836301293648834223172419022725145445",
            'segment2': "36026487402470099740341006948"
        }
        
        for name, segment in segments.items():
            # Converte dígitos para hex (1-9 = 1-9, 0 = 0)
            hex_str = ""
            for char in segment:
                if char == '0':
                    hex_str += '0'
                else:
                    hex_str += char
            
            # Agrupa em pares e converte para ASCII
            try:
                # Converte para base 16
                hex_value = hex(int(segment))[2:]
                # Decodifica como bytes
                decoded = bytes.fromhex(hex_value).decode('ascii', errors='ignore')
                print(f"{name} decodificado: {decoded}")
            except:
                print(f"Erro ao decodificar {name}")
        
        self.solutions['salphaseion'] = {
            'abba1': decoded1,
            'abba2': decoded2
        }
    
    def try_decrypt_final_aes(self):
        """Tenta descriptografar o blob AES final do SalPhaseion"""
        print("\n=== Tentando descriptografar o AES final ===")
        
        # Blob AES do SalPhaseion (removendo espaços)
        aes_blob = "U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9z"
        aes_blob += "QvX0t8v3jPB4okpspxebRi6sE1BMl5HI8Rku+KejUqTvdWOX6nQjSpepXwGuN/jJ"
        
        # Possíveis senhas baseadas nas dicas
        possible_passwords = [
            "matrixsumlist",
            "entermatrixsumlist",
            "matrixsumlistenter",
            "lastwordsbeforearchichoice",
            "thispassword",
            "lastwordsbeforearchichoicethispassword",
            "shabefanstoo",
            "sha256anstoo"
        ]
        
        print(f"Testando {len(possible_passwords)} possíveis senhas...")
        
        for password in possible_passwords:
            sha256_pass = hashlib.sha256(password.encode()).hexdigest()
            print(f"Tentando senha: {password} (SHA256: {sha256_pass[:16]}...)")
            
            # Salva o blob em arquivo temporário
            with open('/tmp/aes_blob.txt', 'w') as f:
                f.write(aes_blob)
            
            # Tenta descriptografar usando openssl
            try:
                result = subprocess.run(
                    f"openssl enc -aes-256-cbc -d -a -in /tmp/aes_blob.txt -pass pass:{sha256_pass}",
                    shell=True,
                    capture_output=True,
                    text=True
                )
                
                if result.returncode == 0 and len(result.stdout) > 0:
                    print(f"✓ SUCESSO! Senha encontrada: {password}")
                    print(f"Texto descriptografado: {result.stdout}")
                    self.solutions['final_aes'] = {
                        'password': password,
                        'decrypted': result.stdout
                    }
                    return result.stdout
            except Exception as e:
                pass
        
        print("✗ Nenhuma senha funcionou ainda. Pode ser necessário mais análise.")
        return None
    
    def generate_report(self):
        """Gera um relatório com todas as soluções encontradas"""
        print("\n" + "="*60)
        print("RELATÓRIO FINAL - GSMG.IO 5 BTC PUZZLE")
        print("="*60)
        
        print("\n### SOLUÇÕES ENCONTRADAS ###")
        for phase, solution in self.solutions.items():
            print(f"\n{phase.upper()}:")
            if isinstance(solution, dict):
                for key, value in solution.items():
                    if isinstance(value, str) and len(value) > 100:
                        print(f"  {key}: {value[:100]}...")
                    else:
                        print(f"  {key}: {value}")
            else:
                print(f"  {solution}")
        
        print("\n### STATUS ###")
        print("✓ Fase 1: Resolvida (gsmg.io/theseedisplanted)")
        print("✓ Fase 2: Resolvida (senha: causality)")
        print("✓ Fase 3: Resolvida (múltiplas partes concatenadas)")
        print("⚠ SalPhaseion: Parcialmente resolvida")
        print("✗ Chave Privada Final: NÃO ENCONTRADA")
        
        print("\n### PRÓXIMOS PASSOS ###")
        print("1. Analisar mais profundamente o padrão de codificação do SalPhaseion")
        print("2. Tentar diferentes combinações de senhas para o AES final")
        print("3. Procurar por padrões ocultos nas imagens")
        print("4. Verificar se há atualizações da comunidade sobre novas descobertas")

def main():
    solver = GSMGPuzzleSolver()
    
    print("="*60)
    print("GSMG.IO 5 BTC PUZZLE SOLVER")
    print("="*60)
    
    # Resolve cada fase
    solver.solve_phase1_matrix()
    solver.solve_phase2()
    solver.solve_phase3()
    solver.decode_salphaseion_segments()
    solver.try_decrypt_final_aes()
    
    # Gera relatório final
    solver.generate_report()

if __name__ == "__main__":
    main()