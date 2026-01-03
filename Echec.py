import pygame

pygame.init()
"""
pygame.mixer.init()

pygame.mixer.music.load("Songs/song_pour_echec_python.mp3")
pygame.mixer.music.play(-1)"""


# Grille
def afficher_grille():
    for ligne in range(NB_ROW):
        for row in range(NB_COL):
            rect = pygame.Rect(row * cell_size, ligne * cell_size, cell_size, cell_size)
            pygame.draw.rect(screen, NOIR, rect, width=1)
            
            
            
class Piece:
    def __init__(self, posRow, posInRow, name: str, color: str, image=None):
        self.x = posInRow * cell_size
        self.y = posRow * cell_size
        self.posInRow = posInRow
        self.row = posRow
        
        self.name = name
        type = name.split("_")
        self.type = type[0]
        self.color = color
        self.image = image
        self.img = pygame.transform.scale(self.image, (cell_size, cell_size))
        self.rect = self.img.get_rect(topleft=(self.x, self.y))

    
    def draw(self):
        screen.blit(self.img, (self.x, self.y))

    def update_position(self):
        self.x = self.posInRow * cell_size
        self.y = self.row * cell_size
        self.rect.topleft = (self.x, self.y)

    
    def update_image(self, image):
        self.img = pygame.transform.scale(image, (cell_size, cell_size))
        self.rect = self.img.get_rect(topleft=(self.x, self.y))



# fonctions
def AffichagePiece():
    global pieces_noire, pieces_blanche
    for pieceNoire in pieces_noire:
        pieceNoire.draw()
    for pieceBlanche in pieces_blanche:
        pieceBlanche.draw()
        

def Deplacement_Pion(pos1, pos2, pion_select): # en colone et position dans la colone (ou ligne)
    global TourBlanc, TourNoire
    """
        / \                                                                  / \ 
       / | \     La capacité du pion a mangé n'as pas été encore programmé  / | \ 
      /__.__\                                                              /__.__\ 

    """
    pos2_inRow = pos2[1]
    pos2_row = pos2[0]
    pos1_inRow = pos1[1]
    pos1_row = pos1[0]

    if pion_select.color == "blanc":
        color = "b"
    else:
        color = "n"

    # Déplacement vertical simple
    if pos2_inRow == pos1_inRow:
        if color == "b":
            if pos1_row > pos2_row:
                if bord[pos2_row][pos2_inRow] != "   ":
                    return 0
                else:
                    if pos1_row == 6 and pos2_row == 4:
                        TourBlanc = False
                        TourNoire = True

                        pion_select.row = pos2_row
                        pion_select.posInRow = pos2_inRow
                        pion_select.update_position()

                        bord[pos2_row][pos2_inRow] = pion_select.name
                        bord[pos1_row][pos1_inRow] = "   "
                    elif pos1_row == 1 and pos2_row == 0:
                        pass # Promotion
                    elif pos2_row == pos1_row - 1:
                        TourBlanc = False
                        TourNoire = True

                        pion_select.row = pos2_row
                        pion_select.posInRow = pos2_inRow
                        pion_select.update_position()

                        bord[pos2_row][pos2_inRow] = pion_select.name
                        bord[pos1_row][pos1_inRow] = "   "
                    else:
                        return 0

        if color == "n":
            if pos1_row < pos2_row:
                if pos1_row == 1 and pos2_row == 3:
                    TourBlanc = True
                    TourNoire = False

                    pion_select.row = pos2_row
                    pion_select.posInRow = pos2_inRow
                    pion_select.update_position()

                    bord[pos2_row][pos2_inRow] = pion_select.name
                    bord[pos1_row][pos1_inRow] = "   "
                elif pos1_row == 6 and pos2_row == 7:
                    pass # Promotion
                elif pos2_row == pos1_row + 1:
                    TourBlanc = True
                    TourNoire = False

                    pion_select.row = pos2_row
                    pion_select.posInRow = pos2_inRow
                    pion_select.update_position()

                    bord[pos2_row][pos2_inRow] = pion_select.name
                    bord[pos1_row][pos1_inRow] = "   "
                else:
                    return 0

    # Capture diagonale pour les pions
    elif abs(pos2_inRow - pos1_inRow) == 1:  # Déplacement d'une case en diagonale
        if color == "b" and pos2_row == pos1_row - 1 and bord[pos2_row][pos2_inRow] != "   " and bord[pos2_row][pos2_inRow].split("_")[1] == "n":
            TourBlanc = False
            TourNoire = True

            pion_select.row = pos2_row
            pion_select.posInRow = pos2_inRow
            pion_select.update_position()

            for pieceNoire in pieces_noire:
                if pieceNoire.row == pos2_row and pieceNoire.posInRow == pos2_inRow: # if True -> elimination de la piece
                    pieces_noire.remove(pieceNoire)
                    bord[pos2_row][pos2_inRow] = "   "

            bord[pos2_row][pos2_inRow] = pion_select.name

        elif color == "n" and pos2_row == pos1_row + 1 and bord[pos2_row][pos2_inRow] != "   " and bord[pos2_row][pos2_inRow].split("_")[1] == "b":
            TourBlanc = True
            TourNoire = False

            pion_select.row = pos2_row
            pion_select.posInRow = pos2_inRow
            pion_select.update_position()

            for pieceBlanche in pieces_blanche:
                if pieceBlanche.row == pos2_row and pieceBlanche.posInRow == pos2_inRow: # if True -> elimination de la piece
                    pieces_blanche.remove(pieceBlanche)
                    bord[pos2_row][pos2_inRow] = "   "

            bord[pos2_row][pos2_inRow] = pion_select.name

    return 0

def Deplacement_Tour(pos1, pos2, pion_select):
    global TourBlanc, TourNoire
    pos2_inRow = pos2[1]
    pos2_row = pos2[0]
    pos1_inRow = pos1[1]
    pos1_row = pos1[0]
    
    if pion_select.color == "blanc": # blanc/noire
        color = "b"
    else:
        color = "n"
    if pos1_row == pos2_row: # vertical/horizontal
        direction = "horizontal"
        if pos1_inRow < pos2_inRow:
            direction = "right"
            for i in range(1, pos2_inRow-pos1_inRow):
                if color == "b":
                    if bord[pion_select.row][pion_select.posInRow+i] == "   ":
                        pass
                    elif bord[pion_select.row][pion_select.posInRow+i].split("_")[1] == "n":
            
                        for pieceNoire in pieces_noire:
                            if pieceNoire.row == pion_select.row and pieceNoire.posInRow == pion_select.posInRow+i:
                                if pieceNoire.row == pos2_row and pieceNoire.posInRow == pos2_inRow:

                                    # tue la piece Noire (la remplace)
                                    pieces_noire.remove(pieceNoire)
                                    bord[pos2_row][pos2_inRow] = "   "
                                    break
                                    
                                                            
                                else:
                                    return 0
                    else:
                        return 0
            TourBlanc = False
            TourNoire = True
            pion_select.row = pos2_row
            pion_select.posInRow = pos2_inRow
            pion_select.update_position()

            bord[pos2_row][pos2_inRow] = pion_select.name
            bord[pos1_row][pos1_inRow] = "   "
        
        else:
            direction = "left"
    elif pos1_inRow == pos2_inRow:
        direction = "vertical"
        if pos1_row > pos2_row:
            direction = "top"
        else:
            direction = "down"
    else:
        return 0
    # Deplacement simples
    
    


# Constantes
cell_size = 68
NB_ROW = 8
NB_COL = 8
TAILLE_ECRAN = cell_size * NB_COL
FPS = 60

# Écran et horloge
screen = pygame.display.set_mode((TAILLE_ECRAN, TAILLE_ECRAN))
pygame.display.set_caption("Jeu d'échecs")
clock = pygame.time.Clock()

# Couleurs
BLANC = (255, 255, 255)
NOIR = (0, 0, 0)

# indique le tour
TourBlanc = True
TourNoire = False


bord = [
    ["t_n", "   ", "   ", "   ", "   ", "   ", "   ", "t_n"],
    ["p_n", "p_n", "p_n", "p_n", "p_n", "p_n", "p_n", "p_n"],
    ["   ", "   ", "   ", "   ", "   ", "   ", "   ", "   "],
    ["   ", "   ", "   ", "   ", "   ", "   ", "   ", "   "],
    ["   ", "   ", "   ", "   ", "   ", "   ", "   ", "   "],
    ["   ", "   ", "   ", "   ", "   ", "   ", "   ", "   "],
    ["p_b", "p_b", "p_b", "p_b", "p_b", "p_b", "p_b", "p_b"],
    ["t_b", "   ", "   ", "   ", "   ", "   ", "   ", "t_b"]
]

pieces_noire = []
pieces_blanche = []

posRow = -1
for row in bord:
    posRow += 1
    rowone = row
    posInRow = -1 # pour que ce soit <<0>> au premier tour du <<for>>
    for case in rowone:
        posInRow += 1
        if not case == "   ":
            piece = case.split("_")
            pieceColor = piece[1]
            if pieceColor == "n":
                if piece[0] == "p":
                    img = pygame.image.load("Image/Pions Noires/PionNoire(30x38).png")
                    pieces_noire.append(Piece(posRow, posInRow, case, "noire", img))
                
                elif piece[0] == "t":
                    img = pygame.image.load("Image/Pions Noires/TourNoire(30x38).png")
                    pieces_noire.append(Piece(posRow, posInRow, case, "noire", img))
                    
            elif pieceColor == "b":
                if piece[0] == "p":
                    img = pygame.image.load("Image/Pions Blancs/PionBlanc(30x38).png")
                    pieces_blanche.append(Piece(posRow, posInRow, case, "blanc", img))
                    
                elif piece[0] == "t":
                    img = pygame.image.load("Image/Pions Blancs/TourBlanc(30x38).png")
                    pieces_blanche.append(Piece(posRow, posInRow, case, "blanc", img))
        
        
# Variable globale pour la pièce sélectionnée
pion_select = None
jeu_en_cours = True

# Boucle principale
while jeu_en_cours:
    screen.fill(BLANC)
    afficher_grille()
    AffichagePiece()
    
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jeu_en_cours = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos1 = pygame.mouse.get_pos()

            # Détermine la liste des pions selon le tour
            if TourBlanc:
                liste_pions = pieces_blanche
            else:
                liste_pions = pieces_noire

            for pion_x in liste_pions:
                if pion_x.rect.collidepoint(pos1):
                    pion_select = pion_x
                    posInRow1 = pion_x.x // cell_size
                    row1 = pion_x.y // cell_size
                    break


        elif event.type == pygame.MOUSEBUTTONUP:
            if pion_select is not None:
                pos = pygame.mouse.get_pos()
                posInRow2 = pos[0] // cell_size
                row2 = pos[1] // cell_size
                if not (0 <= row2 < 8 and 0 <= posInRow2 < 8):
                    pion_select = None
                    continue





                if pion_select.type == "p":
                    Deplacement_Pion((row1, posInRow1), (row2, posInRow2), pion_select)
                elif pion_select.type == "t":
                    Deplacement_Tour((row1, posInRow1), (row2, posInRow2), pion_select)

    clock.tick(FPS)
