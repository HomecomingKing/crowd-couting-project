import cv2

def main():
    # Tenta abrir a webcam padrão (geralmente o ID é 0).
    # Se você tiver mais de uma câmera, pode tentar 1, 2, etc.
    cap = cv2.VideoCapture(0)

    # Verifica se a câmera foi aberta com sucesso
    if not cap.isOpened():
        print("Erro: Não foi possível abrir a câmera.")
        print("Dica: Se tiver mais de uma câmera, tente alterar o número em cv2.VideoCapture(1)")
        return

    print("Câmera aberta com sucesso! Pressione 'q' na janela do vídeo para sair.")

    # Loop principal para capturar e exibir os quadros da câmera
    while True:
        # Lê um quadro (frame) da câmera. 'ret' é um booleano (True/False) 
        # que indica se a leitura foi bem-sucedida. 'frame' é a imagem.
        ret, frame = cap.read()

        # Se não conseguiu ler o quadro (ex: fim do vídeo ou erro), encerra o loop
        if not ret:
            print("Não foi possível receber o quadro. Encerrando...")
            break

        # Mostra o quadro em uma janela chamada "Teste de Camera"
        cv2.imshow("Teste de Camera", frame)

        # Espera por 1 milissegundo. Se a tecla 'q' for pressionada, quebra o loop.
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Libera os recursos ao final
    print("Fechando a janela e liberando a câmera...")
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()