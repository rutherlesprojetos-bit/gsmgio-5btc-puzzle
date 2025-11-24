#!/usr/bin/env python3
"""
Script de teste para verificar se os solvers estão funcionando
"""

import sys
import importlib.util

def test_import(module_name, file_path):
    """Testa se um módulo pode ser importado"""
    try:
        spec = importlib.util.spec_from_file_location(module_name, file_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return True
    except Exception as e:
        print(f"❌ Erro ao importar {module_name}: {e}")
        return False

def main():
    print("="*60)
    print("TESTE DOS SOLVERS - GSMG.IO PUZZLE")
    print("="*60)
    
    modules = {
        "gsmg_puzzle_solver": "/workspace/gsmg_puzzle_solver.py",
        "advanced_decoder": "/workspace/advanced_decoder.py",
        "final_solver": "/workspace/final_solver.py"
    }
    
    print("\n📋 Testando importação dos módulos...")
    all_ok = True
    
    for name, path in modules.items():
        print(f"  • {name}: ", end="")
        if test_import(name, path):
            print("✅ OK")
        else:
            print("❌ FALHOU")
            all_ok = False
    
    print("\n📊 Resumo das Descobertas Conhecidas:")
    print("-" * 40)
    discoveries = {
        "Fase 1": "gsmg.io/theseedisplanted",
        "Fase 2 senha": "causality",
        "ABBA1": "matrixsumlist",
        "ABBA2": "enter",
        "Status AES final": "❌ Não resolvido"
    }
    
    for key, value in discoveries.items():
        print(f"  • {key}: {value}")
    
    if all_ok:
        print("\n✅ Todos os módulos estão funcionando!")
        print("Execute os solvers individualmente para análise completa:")
        print("  python3 gsmg_puzzle_solver.py")
        print("  python3 advanced_decoder.py")
        print("  python3 final_solver.py")
    else:
        print("\n⚠️ Alguns módulos falharam. Verifique as dependências:")
        print("  pip install -r requirements.txt")
    
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())