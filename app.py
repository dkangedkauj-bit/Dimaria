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
# ===== L'ÉCRAN DE DIMARIA-AI =====
import gradio as gr

ARRIERE_PLANS = [
    "Rue d'Abidjan",
    "Scène de concert",
    "Plage",
    "Salon moderne",
    "Terrain de foot",
    "Studio photo",
]

def traiter(photo, video_danse, arriere_plan):
    if photo is None:
        raise gr.Error("Ajoute d'abord la photo du personnage")
    if video_danse is None:
        raise gr.Error("Ajoute d'abord la vidéo de danse")
    # Pour l'instant : on met le filigrane sur la vidéo
    # Le modèle de danse + arrière-plan réaliste arrivent à l'étape suivante
    return ajouter_filigrane(video_danse, "dimaria_resultat.mp4")

ecran = gr.Interface(
    fn=traiter,
    inputs=[
        gr.Image(type="filepath", label="1. Photo du personnage"),
        gr.Video(label="2. Vidéo de danse"),
        gr.Dropdown(choices=ARRIERE_PLANS, value="Rue d'Abidjan", label="3. Arrière-plan réaliste"),
    ],
    outputs=gr.Video(label="Ta vidéo Dimaria-ai"),
    title="Dimaria-ai",
    description="Envoie une photo + une vidéo de danse, Dimaria-ai fait danser ton personnage, pieds au sol, dans un décor réaliste.",
)

if __name__ == "__main__":
    ecran.launch()
