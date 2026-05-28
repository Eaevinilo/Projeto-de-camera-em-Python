import cv2

def iniciar_camera():

    video = cv2.VideoCapture(0)
    
    
    if not video.isOpened():
        print("Erro: Não foi possível acessar a câmera.")
        return

    print("Câmera iniciada com sucesso!")
    print("Pressione a tecla 'q' para fechar a janela.")

    while True:
        # Captura o frame atual da câmera
        # 'conectado' é um booleano (True/False) e 'frame' é a imagem em si
        conectado, frame = video.read()
        
        if not conectado:
            print("Erro ao receber o sinal da câmera.")
            break

        
        cv2.imshow('Minha Camera - Python', frame)

        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

   
    video.release()
    cv2.destroyAllWindows()
    print("Câmera encerrada.")

if __name__ == "__main__":
    iniciar_camera()