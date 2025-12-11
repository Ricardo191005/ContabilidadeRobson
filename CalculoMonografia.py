import numpy as np

def calcular_pl(preco_acao, lpa):
    """Calcula o múltiplo Preço/Lucro (P/L)."""
    if lpa != 0:
        return preco_acao / lpa
    return 0

def calcular_ke(rf, beta, premio_risco_mercado):
    """Calcula o Custo do Capital Próprio (Ke) via CAPM."""
    return rf + beta * premio_risco_mercado

def calcular_wacc(ke, kd, t, peso_e, peso_d):
    """Calcula o Custo Médio Ponderado de Capital (WACC)."""
    # Kd (pós-imposto)
    kd_pos_imposto = kd * (1 - t)
    
    # WACC
    wacc = (peso_e * ke) + (peso_d * kd_pos_imposto)
    return wacc

def calcular_fcd(fcf_projetados, wacc, taxa_g, caixa, divida_total, n_acoes):
    """
    Calcula o Valor Presente dos FCFs e o Valor Justo por Ação (DCF).
    fcf_projetados deve ser uma lista ou array de FCFs.
    """
    n = len(fcf_projetados)
    
    # 1. Cálculo do Valor Presente dos FCFs (VPL)
    vpl_fcf = 0
    for t, fcf in enumerate(fcf_projetados, 1):
        vpl_fcf += fcf / ((1 + wacc) ** t)
    
    # 2. Cálculo do Valor Terminal (TV)
    fcf_n_mais_1 = fcf_projetados[-1] * (1 + taxa_g)
    
    if wacc <= taxa_g:
        print("Erro: WACC deve ser maior que a taxa de crescimento perpétua (g).")
        return None
        
    # TV no último ano de projeção
    tv_n = fcf_n_mais_1 / (wacc - taxa_g)
    
    # 3. Cálculo do Valor Presente do Valor Terminal (VPT)
    vpt = tv_n / ((1 + wacc) ** n)
    
    # 4. Cálculo do Enterprise Value (EV)
    ev = vpl_fcf + vpt
    
    # 5. Cálculo do Equity Value
    equity_value = ev + caixa - divida_total
    
    # 6. Cálculo do Valor Justo por Ação
    valor_justo_por_acao = equity_value / n_acoes
    
    return {
        "VPL_FCF": vpl_fcf,
        "Valor_Terminal_n": tv_n,
        "VPT": vpt,
        "EV": ev,
        "Equity_Value": equity_value,
        "Valor_Justo_por_Acao": valor_justo_por_acao
    }

# 1. Dados para P/L (2024)
PRECO_SAMSUNG_2024 = 78500  # KRW
LPA_SAMSUNG_2024 = 8800    # KRW
N_ACOES_SAMSUNG = 6_000_000_000

# 2. Dados para WACC (30/12/2024)
RF = 0.0350       # R_f: Taxa Livre de Risco (3.50%)
BETA = 0.95       # Beta
PREMIO_MERCADO = 0.0550 # Prêmio de Risco de Mercado (5.50%)
KD = 0.0500       # K_d: Custo da Dívida antes do imposto (5.00%)
T = 0.2420        # T: Alíquota de Imposto (24.20%)
PESO_E = 0.797    # Peso do Capital Próprio (79.7%)
PESO_D = 0.203    # Peso da Dívida (20.3%)

# 3. Dados para FCD (Valores em KRW Bilhões)
FCF_PROJETADOS = [48000, 51000, 54000, 57000, 60000] # FCF 2025 a 2029
TAXA_G = 0.0300   # Taxa de Crescimento Perpétua (3.00%)
CAIXA = 150000    # Caixa e Equivalentes (KRW Bilhões)
DIVIDA = 120000   # Dívida Total (KRW Bilhões)

# --- EXECUÇÃO DOS CÁLCULOS ---

# 1. Avaliação Relativa (P/L)
pl_samsung = calcular_pl(PRECO_SAMSUNG_2024, LPA_SAMSUNG_2024)

# 2. WACC
ke = calcular_ke(RF, BETA, PREMIO_MERCADO)
wacc = calcular_wacc(ke, KD, T, PESO_E, PESO_D)

# 3. FCD
resultados_fcd = calcular_fcd(
    FCF_PROJETADOS, 
    wacc, 
    TAXA_G, 
    CAIXA, 
    DIVIDA, 
    N_ACOES_SAMSUNG
)


print("--- RESULTADOS DA AVALIAÇÃO DA SAMSUNG (30/12/2024) ---")
print("\n[1] Avaliação Relativa")
print(f"Múltiplo P/L (2024): {pl_samsung:.2f}x")

print("\n[2] WACC e Custo de Capital")
print(f"Custo do Capital Próprio (Ke): {ke * 100:.2f}%")
print(f"WACC: {wacc * 100:.2f}%")

print("\n[3] Fluxo de Caixa Descontado (Valores em KRW Bilhões)")
if resultados_fcd:
    valor_justo_acao = resultados_fcd['Valor_Justo_por_Acao'] 
    
    print(f"VPL dos FCFs (2025-2029): {resultados_fcd['VPL_FCF']:.0f}")
    print(f"Valor Terminal (em 2029): {resultados_fcd['Valor_Terminal_n']:.0f}")
    print(f"Valor Presente do TV (VPT): {resultados_fcd['VPT']:.0f}")
    print("-" * 30)
    print(f"Enterprise Value (EV): {resultados_fcd['EV']:.0f}")
    print(f"Equity Value: {resultados_fcd['Equity_Value']:.0f}")
    print("-" * 30)
    print(f"Valor Justo por Ação (DCF): {valor_justo_acao:.0f} KRW")
    
    desconto = (valor_justo_acao / PRECO_SAMSUNG_2024) - 1
    
    print(f"Preço de Mercado: {PRECO_SAMSUNG_2024} KRW")
    print(f"Desconto/Prêmio do Mercado: {desconto * 100:.2f}%")