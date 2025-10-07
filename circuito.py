import cv2
import numpy as np
import matplotlib.pyplot as plt

def encontrar_letras_t():
    """
    Exercício - Aula 03: Encontrar letras 'T' na imagem de circuito.
    
    Processo:
    1. Carrega e segmenta a imagem em binário
    2. Cria elemento estruturante em forma de T
    3. Realiza erosão para criar marcadores
    4. Reconstrói apenas as letras T usando dilatação condicional geodésica
    
    A reconstrução geodésica garante que apenas objetos com formato T 
    completo sejam recuperados, eliminando falsos positivos.
    """
    
    # Passo 1: Carregar a imagem
    img = cv2.imread('circuito.jpg')
    
    # Passo 2: Converter para grayscale
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Passo 3: Segmentação - binarização
    # Usar threshold adaptativo para lidar com iluminação irregular
    _, img_bw = cv2.threshold(img_gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # Inverter se necessário (letras devem estar em branco)
    if np.mean(img_bw) > 127:
        img_bw = cv2.bitwise_not(img_bw)
    
    # Passo 4: Criar elemento estruturante em forma de T
    # Este é o formato característico da letra T
    elemento_T = np.array([
        [1, 1, 1, 1, 1],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0]
    ], dtype=np.uint8)
    
    # Passo 5a: CRIAR IMAGEM DE MARCADORES
    # Erosão com elemento estruturante T para encontrar apenas pixels 
    # que fazem parte de letras T completas
    marcadores = cv2.erode(img_bw, elemento_T, iterations=1)
    
    # Salvar imagem de marcadores
    cv2.imwrite('marcadores.png', marcadores)
    
    # Passo 5b: RECONSTRUÇÃO CONDICIONAL GEODÉSICA
    # Reconstrói apenas as letras T a partir dos marcadores
    # Usa a imagem original como máscara/condição
    
    # Elemento estruturante para dilatação (conectividade)
    elemento_dil = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    
    # Reconstrução geodésica por dilatação iterativa
    # A imagem marcadores é dilatada iterativamente, mas limitada pela imagem original
    reconstrucao = marcadores.copy()
    reconstrucao_anterior = np.zeros_like(reconstrucao)
    
    # Itera até convergência (quando não há mais mudanças)
    while not np.array_equal(reconstrucao, reconstrucao_anterior):
        reconstrucao_anterior = reconstrucao.copy()
        # Dilata os marcadores
        reconstrucao = cv2.dilate(reconstrucao, elemento_dil, iterations=1)
        # Limita pela imagem original (operação AND condicional)
        reconstrucao = cv2.bitwise_and(reconstrucao, img_bw)
    
    # Salvar resultado final
    cv2.imwrite('letras_T_reconstruidas.png', reconstrucao)
    
    # Visualização dos resultados
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    axes[0, 0].imshow(img_gray, cmap='gray')
    axes[0, 0].set_title('Imagem Original (Grayscale)')
    axes[0, 0].axis('off')
    
    axes[0, 1].imshow(img_bw, cmap='gray')
    axes[0, 1].set_title('Imagem Segmentada (Binária)')
    axes[0, 1].axis('off')
    
    axes[1, 0].imshow(marcadores, cmap='gray')
    axes[1, 0].set_title('(a) Imagem de Marcadores')
    axes[1, 0].axis('off')
    
    axes[1, 1].imshow(reconstrucao, cmap='gray')
    axes[1, 1].set_title('(b) Letras T Reconstruídas')
    axes[1, 1].axis('off')
    
    plt.tight_layout()
    plt.savefig('resultado_completo.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    print("Processamento concluído!")
    print("Arquivos salvos:")
    print("  - marcadores.png (item a)")
    print("  - letras_T_reconstruidas.png (item b)")
    print("  - resultado_completo.png (visualização completa)")

# Executar a solução
if __name__ == "__main__":
    encontrar_letras_t()