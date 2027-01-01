import cv2

# ===== DIMARIA-AI =====
# Le filigrane au milieu de chaque vidéo

def ajouter_filigrane(video_entree, video_sortie, texte="dimaria-ai"):
    cap = cv2.VideoCapture(video_entree)
    largeur = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    hauteur = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    sortie = cv2.VideoWriter(video_sortie, cv2.VideoWriter_fourcc(*"mp4v"), fps, (largeur, hauteur))

    while True:
        ok, image = cap.read()
        if not ok:
            break
        copie = image.copy()
        taille = cv2.getTextSize(texte, cv2.FONT_HERSHEY_SIMPLEX, 1.5, 3)[0]
        x = (largeur - taille[0]) // 2
        y = (hauteur + taille[1]) // 2
        cv2.putText(copie, texte, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)
        image = cv2.addWeighted(copie, 0.4, image, 0.6, 0)
        sortie.write(image)

    cap.release()
    sortie.release()
    return video_sortie

# ===== LE CERVEAU DE DIMARIA-AI =====
# Ici, on mettra la partie qui fait danser Dimaria

def creer_video(photo, video_danse):
    # 1. L'IA fait danser le personnage de la photo
    #    (on branche le modèle de danse ici, prochaine étape)
    video_brute = video_danse  # temporaire

    # 2. On ajoute le filigrane au milieu
    video_finale = ajouter_filigrane(video_brute, "dimaria_resultat.mp4")

    return video_finale
