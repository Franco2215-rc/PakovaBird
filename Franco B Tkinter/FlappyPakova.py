import tkinter as tk
from PIL import Image, ImageTk
import pygame
import random


# CONFIGURACIÓN


ANCHO = 500
ALTO = 700

GRAVEDAD = 0.6
SALTO = -10
ESPACIO = 260

pygame.mixer.init()


# CLASE

class FlappyPakova:

    def __init__(self, root):

        self.root = root
        self.root.title("🐦 Flappy Pakova")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root,
            width=ANCHO,
            height=ALTO,
            highlightthickness=0
        )
        self.canvas.pack()

        self.record = self.cargar_record()

        self.cargar_recursos()
        self.menu_principal()


    # RECURSOS
   
    def cargar_recursos(self):

        self.fondo_img = ImageTk.PhotoImage(
        Image.open("Assets/sprites/fondo.png").resize((ANCHO, ALTO))
    )

        self.nube_img = ImageTk.PhotoImage(
        Image.open("Assets/sprites/nubes.png").resize((180, 80))
    )

    
    
    

        # CARGAR GIF ANIMADO
        self.frames = []

        gif = Image.open("Assets/sprites/Patosaltando.gif")

        for i in range(gif.n_frames):
            gif.seek(i)

            frame = gif.copy().convert("RGBA")

            # Voltear horizontalmente
            frame = frame.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

           #

            frame = frame.resize((80, 80))

            self.frames.append(
            ImageTk.PhotoImage(frame)
            )

            self.frame_actual = 0
    
            #Sonidos
            self.salto_sound = pygame.mixer.Sound(
            "Assets/sonidos/SonidoSalto.mp3"
    )

            self.moneda_sound = pygame.mixer.Sound(
            "Assets/sonidos/moneda.mp3"
    )

            self.gameover_sound = pygame.mixer.Sound(
            "Assets/sonidos/Gameover.mp3"
    )
    
    # RECORD
    

    def cargar_record(self):

        try:
            with open("record.txt", "r") as f:
                return int(f.read())
        except:
            return 0

    def guardar_record(self):

        with open("record.txt", "w") as f:
            f.write(str(self.record))

    
    # MENÚ
    

    def menu_principal(self):

        self.canvas.delete("all")

        self.canvas.create_image(
            ANCHO // 2,
            ALTO // 2,
            image=self.fondo_img
        )

        self.canvas.create_text(
            250,
            150,
            text="FLAPPY PAKOVA",
            font=("Arial", 28, "bold"),
            fill="black"
        )

        tk.Button(
            self.root,
            text="Jugar",
            font=("Arial", 14, "bold"),
            command=self.iniciar_juego
        ).place(x=210, y=250)

        tk.Button(
            self.root,
            text="Salir",
            font=("Arial", 14, "bold"),
            command=self.root.destroy
        ).place(x=210, y=300)

        

    
    # JUEGO
    

    def iniciar_juego(self):

        for w in self.root.place_slaves():
            w.destroy()

        try:
            pygame.mixer.music.load(
                "Assets/sonidos/Musicadefondo.mp3"
            )
            pygame.mixer.music.play(-1)
        except:
            pass

        self.canvas.delete("all")

        self.canvas.create_image(
            ANCHO // 2,
            ALTO // 2,
            image=self.fondo_img
        )

        self.puntos = 0
        self.velocidad = 4
        self.y = ALTO // 2
        self.vel_y = 0
        self.fin = False

        self.contador = 0
        self.tubos = []

        self.pato = self.canvas.create_image(
            120,
            self.y,
            image=self.frames[0]
        )
        self.animar_pato()

        self.txt = self.canvas.create_text(
            250,
            40,
            text="Puntos: 0",
            font=("Arial", 18, "bold"),
            fill="black"
        )

        self.txt_record = self.canvas.create_text(
            430,
            40,
            text=f"Record: {self.record}",
            font=("Arial", 12, "bold"),
            fill="black"
        )

        self.root.bind(
            "<space>",
            self.saltar
        )

        self.actualizar()



   
    # SALTO
    
    def animar_pato(self):

        if self.fin:
            return

        self.frame_actual = (
        self.frame_actual + 1
    ) % len(self.frames)

        self.canvas.itemconfig(
        self.pato,
        image=self.frames[self.frame_actual]
    )

        self.root.after(
        80,
        self.animar_pato
    )

    def saltar(self, event=None):
        
        if self.fin:
            return

        try:
            self.salto_sound.play()
        except:
            pass

        self.vel_y = SALTO


    # TUBOS
    

    def crear_tubo(self):

        hueco = random.randint(220, 480)

        arriba = self.canvas.create_rectangle(
            ANCHO,
            0,
            ANCHO + 80,
            hueco - ESPACIO // 2,
            fill="green",
            outline="darkgreen"
        )

        abajo = self.canvas.create_rectangle(
            ANCHO,
            hueco + ESPACIO // 2,
            ANCHO + 80,
            ALTO,
            fill="green",
            outline="darkgreen"
        )

        self.tubos.append({
            "arriba": arriba,
            "abajo": abajo,
            "contado": False
        })

    
    # GAME OVER
   

    def game_over(self):

        if self.fin:
            return

        self.fin = True

        try:
            self.gameover_sound.play()
        except:
            pass

        if self.puntos > self.record:
            self.record = self.puntos
            self.guardar_record()

        self.canvas.create_text(
            250,
            300,
            text="GAME OVER",
            fill="red",
            font=("Arial", 30, "bold")
        )

        tk.Button(
            self.root,
            text="Reiniciar",
            font=("Arial", 14, "bold"),
            command=self.iniciar_juego
        ).place(x=200, y=350)


    # ACTUALIZAR

    def actualizar(self):

        if self.fin:
            return

        self.vel_y += GRAVEDAD
        self.y += self.vel_y

        self.canvas.coords(
            self.pato,
            120,
            self.y
        )

        self.contador += 1

        if self.contador % 100 == 0:
            self.crear_tubo()
#hitbox pato
        px1 = 120 - 30
        py1 = self.y - 30
        px2 = 120 + 30
        py2 = self.y + 30

        if hasattr(self, "debug_hitbox"):
            self.canvas.coords(
            self.debug_hitbox,
            px1, py1, px2, py2
    )
        #else:
         #   self.debug_hitbox = self.canvas.create_rectangle(
          #  px1, py1, px2, py2,
           # outline="red",
            #width=2
    #)

        nuevos_tubos = []

        for tubo in self.tubos:

            arriba = tubo["arriba"]
            abajo = tubo["abajo"]

            self.canvas.move(
                arriba,
                -self.velocidad,
                0
            )

            self.canvas.move(
                abajo,
                -self.velocidad,
                0
            )

            coords_arriba = self.canvas.coords(arriba)
            coords_abajo = self.canvas.coords(abajo)

            if not coords_arriba:
                continue

            if (
                not tubo["contado"]
                and coords_arriba[2] < 120
            ):

                tubo["contado"] = True

                self.puntos += 1

                self.canvas.itemconfig(
                    self.txt,
                    text=f"Puntos: {self.puntos}"
                )

                try:
                    self.moneda_sound.play()
                except:
                    pass

                self.velocidad = min(
                    10,
                    4 + self.puntos // 10
                )

            ax1, ay1, ax2, ay2 = coords_arriba
            bx1, by1, bx2, by2 = coords_abajo

            choque_arriba = (
                px2 > ax1 and
                px1 < ax2 and
                py2 > ay1 and
                py1 < ay2
            )

            choque_abajo = (
                px2 > bx1 and
                px1 < bx2 and
                py2 > by1 and
                py1 < by2
            )

            if choque_arriba or choque_abajo:
                self.game_over()
                return

            if coords_arriba[2] > 0:
                nuevos_tubos.append(tubo)
            else:
                self.canvas.delete(arriba)
                self.canvas.delete(abajo)

        self.tubos = nuevos_tubos

        if self.y < 0 or self.y > ALTO:
            self.game_over()
            return

        self.root.after(
            16,
            self.actualizar
        )



# INICIO


root = tk.Tk()
juego = FlappyPakova(root)
root.mainloop() 