import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import math

# Constants globals
G = 9.81  # acceleració de la gravetat en m/s²


def calcular_resultats(massa, angle_graus, coef_fregament=0.0, força_externa=0.0, direccio='amunt'):
    """Calcula les forces i l'acceleració per un pla inclinat."""
    angle_radians = math.radians(angle_graus)
    pes = massa * G
    component_parallel = pes * math.sin(angle_radians)
    component_perpendicular = pes * math.cos(angle_radians)

    # Normalment la força normal és igual a la component perpendicular del pes.
    força_normal = component_perpendicular

    # Fregament amb el coeficient de fregament cinètic i la força normal.
    força_fregament = coef_fregament * força_normal

    # Direcció de la força externa al pla inclinat:
    if direccio == 'amunt':
        força_externa_sign = -força_externa
    else:
        força_externa_sign = força_externa

    # La força resultant és la suma de totes les forces paral·leles al pla.
    força_resultant = component_parallel + força_externa_sign - força_fregament

    # Acceleració segons la segona llei de Newton.
    acceleracio = força_resultant / massa

    return {
        'pes': pes,
        'component_parallel': component_parallel,
        'component_perpendicular': component_perpendicular,
        'força_normal': força_normal,
        'força_fregament': força_fregament,
        'força_resultant': força_resultant,
        'acceleracio': acceleracio,
    }


def validar_input(val, nombre, valor_min=None, valor_max=None, opcional=False):
    """Valida un camp d'entrada numèrica i proporciona un valor float."""
    if not val:
        if opcional:
            return 0.0
        raise ValueError(f"El camp '{nombre}' és obligatori.")

    try:
        valor = float(val.replace(',', '.'))
    except ValueError:
        raise ValueError(f"El camp '{nombre}' ha de ser un nombre vàlid.")

    if valor_min is not None and valor < valor_min:
        raise ValueError(f"El camp '{nombre}' ha de ser >= {valor_min}.")
    if valor_max is not None and valor > valor_max:
        raise ValueError(f"El camp '{nombre}' ha de ser <= {valor_max}.")

    return valor


def dibuixar_plano(canvas, angle_graus, massa=1.0, coef_fregament=0.0, força_externa=0.0, direccio='amunt'):
    """Dibuixa un esquema del pla inclinat amb fletxes de forces més precises.

    Dibuixa pes (vertical), normal (perpendicular al pla), fregament (paral·lel al
    pla, orientat en funció de la tendència) i força externa si existeix. Les
    longituds de les fletxes es reescala segons les magnituds de les forces.
    """
    canvas.delete('all')
    canvas.update_idletasks()
    ample = int(canvas.winfo_width())
    alt = int(canvas.winfo_height())
    if ample <= 1:
        ample = int(canvas.cget('width') or 300)
    if alt <= 1:
        alt = int(canvas.cget('height') or 500)

    padding = 20
    extra_vertical = min(120, max(40, alt // 10))
    top_margin = padding + extra_vertical
    bottom_margin = padding + int(extra_vertical * 1.8)

    x0 = padding
    y0 = alt - bottom_margin
    x1 = ample - padding
    angle_rad = math.radians(angle_graus)

    if angle_graus <= 0:
        x2 = x1
        y2 = y0
    elif angle_graus >= 90:
        x2 = x0
        y2 = top_margin
    else:
        x2 = x0 + (y0 - top_margin) / math.tan(angle_rad)
        y2 = top_margin
        if x2 > x1:
            x2 = x1
            y2 = y0 - (x1 - x0) * math.tan(angle_rad)
            if y2 < top_margin:
                y2 = top_margin

    # Suport i pla inclinat
    canvas.create_line(x0, y0, x1, y0, width=3, fill='#555555')
    canvas.create_line(x0, y0, x2, y2, width=4, fill='#2c7ec8')
    canvas.create_line(x2, y2, x1, y0, width=2, dash=(4, 4), fill='#999999')

    # Bloc al pla (centrat al mig del tram entre x0 i x2)
    bloc_w = min(60, max(40, abs(x2 - x0) * 0.25))
    bloc_h = min(36, max(24, bloc_w * 0.6))
    bloc_x = x0 + (x2 - x0) * 0.50 - bloc_w / 2
    bloc_y = y0 - (y0 - y2) * 0.50 - bloc_h / 2
    if bloc_x + bloc_w > ample - padding:
        bloc_x = ample - padding - bloc_w
    if bloc_y < top_margin:
        bloc_y = top_margin
    canvas.create_rectangle(bloc_x, bloc_y, bloc_x + bloc_w, bloc_y + bloc_h, fill='#f4a261', outline='#cc7a3d')

    # Fletxes de forces
    mx = bloc_x + bloc_w / 2
    my = bloc_y + bloc_h / 2

    # Calcular forces físiques per a l'escalat i direccions
    resultats = calcular_resultats(massa, angle_graus, coef_fregament, força_externa, direccio)
    pes = resultats['pes']
    força_normal = resultats['força_normal']
    força_fregament = resultats['força_fregament']
    força_resultant = resultats['força_resultant']
    acceleracio = resultats.get('acceleracio', 0.0)

    # Vectors unitari al llarg del pla (tangent up) i normal (perp)
    dx = x2 - x0
    dy = y2 - y0
    seg_len = math.hypot(dx, dy) or 1.0
    tangent_up = (dx / seg_len, dy / seg_len)
    normal = (tangent_up[1], -tangent_up[0])

    # Determinar direcció del fregament (oposada a la tendència de la força resultant)
    if força_resultant > 1e-9:
        # tendència cap avall del pla -> fregament cap amunt
        freg_dir = tangent_up
    else:
        freg_dir = (-tangent_up[0], -tangent_up[1])

    # Direcció força externa segons paràmetre
    if força_externa and força_externa > 0:
        if direccio == 'amunt':
            ext_dir = tangent_up
        else:
            ext_dir = (-tangent_up[0], -tangent_up[1])
    else:
        ext_dir = None

    # Escalat de fletxes (px per Newton aproximat), amb límits visuals
    max_display = 100.0
    max_force = max(pes, força_normal, força_fregament, abs(força_resultant), força_externa, 1.0)
    scale = max_display / max_force

    def draw_vector(origin_x, origin_y, vec_dir, magnitude, color, label, width=3):
        length = max(12, min(160, magnitude * scale))
        ex = origin_x + vec_dir[0] * length
        ey = origin_y + vec_dir[1] * length
        canvas.create_line(origin_x, origin_y, ex, ey, arrow='last', width=width, fill=color)
        # Etiqueta lleugerament desplaçada
        lx = origin_x + vec_dir[0] * (length + 10) - 6
        ly = origin_y + vec_dir[1] * (length + 10) - 6
        canvas.create_text(lx, ly, text=label, fill=color, font=('Segoe UI', 9, 'bold'))

    # Pes: sempre vertical cap avall, iniciant des de la part superior del bloc
    weight_dir = (0, 1)
    weight_origin = (mx, bloc_y + bloc_h * 0.15)
    draw_vector(weight_origin[0], weight_origin[1], weight_dir, pes, '#e63946', 'P', width=4)

    # Força normal: perpendicular al pla
    # Un normal cap a fora del pla per a un pla inclinant cap a la dreta
    n_len = math.hypot(normal[0], normal[1]) or 1.0
    n_unit = (normal[0] / n_len, normal[1] / n_len)
    draw_vector(mx, my, n_unit, força_normal, '#2a9df4', 'N', width=4)

    # Fregament: paral·lel al pla, oposat a la tendència
    draw_vector(mx, my, freg_dir, força_fregament, '#2f8f4a', 'f', width=3)

    # Força externa, si n'hi ha
    if ext_dir is not None and força_externa > 0:
        draw_vector(mx, my, ext_dir, força_externa, '#7b2fa6', 'F_ext', width=3)

    # Acceleració: dibuixar una fletxa paral·lela al pla, segons signe d'acceleració
    # Direcció: acceleracio>0 -> avall del pla (oposat a tangent_up)
    acc_mag = abs(acceleracio)
    if acceleracio > 1e-9:
        acc_dir = (-tangent_up[0], -tangent_up[1])
    else:
        acc_dir = tangent_up
    # Escala visual per acceleració (px per m/s²)
    accel_scale = 60.0
    # Convertim magnitude a una mida visual: fem que el mètode draw_vector admeti magnitud en píxels
    # però mantenim consistència amb la funció existent passant una pseudo-magnitude reescalada
    draw_vector(mx, my, acc_dir, acc_mag * accel_scale, '#b22222', f'a = {acceleracio:.3f} m/s²', width=4)

    # Mostrem angle
    canvas.create_text(ample / 2, alt - padding / 2, text=f'Angle = {angle_graus:.1f}°', fill='#1d3557', font=('Segoe UI', 10, 'italic'))


def mostrar_error(finestra, missatge):
    """Mostra un missatge d'error clar a l'usuari."""
    messagebox.showerror('Error', missatge, parent=finestra)


def processar_càlculs(variables):
    """Llegeix els camps, valida i actualitza els resultats a la interfície."""
    finestra = variables['root']
    try:
        massa = validar_input(variables['massa'].get(), 'massa', valor_min=0.0)
        angle = validar_input(variables['angle'].get(), 'angle', valor_min=0.0, valor_max=90.0)
        coef = validar_input(variables['coef_fregament'].get(), 'coeficient de fregament', valor_min=0.0, opcional=True)
        força_ext = validar_input(variables['força_externa'].get(), 'força externa', valor_min=0.0, opcional=True)
        direccio = variables['direccio'].get()

        resultats = calcular_resultats(massa, angle, coef, força_ext, direccio)

        variables['pes_valor'].set(f"{resultats['pes']:.2f} N")
        variables['parallel_valor'].set(f"{resultats['component_parallel']:.2f} N")
        variables['perpendicular_valor'].set(f"{resultats['component_perpendicular']:.2f} N")
        variables['normal_valor'].set(f"{resultats['força_normal']:.2f} N")
        variables['fregament_valor'].set(f"{resultats['força_fregament']:.2f} N")
        variables['resultant_valor'].set(f"{resultats['força_resultant']:.2f} N")
        variables['acceleracio_valor'].set(f"{resultats['acceleracio']:.3f} m/s²")
        if resultats['acceleracio'] > 0:
            variables['acceleracio_sentit'].set('Avall del pla')
        elif resultats['acceleracio'] < 0:
            variables['acceleracio_sentit'].set('Amunt del pla')
        else:
            variables['acceleracio_sentit'].set('Sense moviment')

        dibuixar_plano(variables['canvas'], angle, massa, coef, força_ext, direccio)

    except ValueError as error:
        mostrar_error(finestra, str(error))


def crear_interficie():
    """Crea i retorna la finestra principal de l'aplicació."""
    root = tk.Tk()
    root.title('Resolució de plans inclinats')
    root.geometry('900x560')
    root.resizable(False, False)

    style = ttk.Style(root)
    style.theme_use('clam')
    style.configure('TLabel', font=('Segoe UI', 10), foreground='#1f2937')
    style.configure('TButton', font=('Segoe UI', 10, 'bold'), padding=6)
    style.configure('TEntry', padding=5)
    style.configure('TRadiobutton', padding=5)
    style.configure('Header.TLabel', font=('Segoe UI', 14, 'bold'))

    contenidor = ttk.Frame(root, padding=16)
    contenidor.pack(fill='both', expand=True)

    # Configuració de columnes/filas per fer que el camp d'esquema ocupi la banda dreta
    contenidor.columnconfigure(0, weight=0)
    contenidor.columnconfigure(1, weight=1)
    contenidor.rowconfigure(1, weight=0)
    contenidor.rowconfigure(2, weight=1)

    # ETIQUETA TÍTOL
    ttk.Label(contenidor, text='Plan inclinat - Dinàmica 1r Batxillerat', style='Header.TLabel').grid(column=0, row=0, columnspan=2, pady=(0, 14))

    # CAMP D'ENTRADA
    camp_entrada = ttk.LabelFrame(contenidor, text="Dades d'entrada", padding=14)
    camp_entrada.grid(column=0, row=1, sticky='nsew', padx=(0, 12), pady=(0, 10))

    massa_var = tk.StringVar()
    angle_var = tk.StringVar()
    coef_var = tk.StringVar()
    força_var = tk.StringVar()
    direccio_var = tk.StringVar(value='amunt')

    ttk.Label(camp_entrada, text='Massa (kg):').grid(column=0, row=0, sticky='w', pady=4)
    ttk.Entry(camp_entrada, textvariable=massa_var, width=18).grid(column=1, row=0, pady=4)

    ttk.Label(camp_entrada, text='Angle (°):').grid(column=0, row=1, sticky='w', pady=4)
    ttk.Entry(camp_entrada, textvariable=angle_var, width=18).grid(column=1, row=1, pady=4)

    ttk.Label(camp_entrada, text='Coef. de fregament:').grid(column=0, row=2, sticky='w', pady=4)
    ttk.Entry(camp_entrada, textvariable=coef_var, width=18).grid(column=1, row=2, pady=4)
    ttk.Label(camp_entrada, text='(opcional)').grid(column=2, row=2, sticky='w', padx=4)

    ttk.Label(camp_entrada, text='Força externa (N):').grid(column=0, row=3, sticky='w', pady=4)
    ttk.Entry(camp_entrada, textvariable=força_var, width=18).grid(column=1, row=3, pady=4)
    ttk.Label(camp_entrada, text='(opcional)').grid(column=2, row=3, sticky='w', padx=4)

    ttk.Label(camp_entrada, text='Direcció de la força:').grid(column=0, row=4, sticky='w', pady=4)
    botons_direccio = ttk.Frame(camp_entrada)
    botons_direccio.grid(column=1, row=4, sticky='w')
    ttk.Radiobutton(botons_direccio, text='Amunt del pla', variable=direccio_var, value='amunt').pack(side='left', padx=(0, 8))
    ttk.Radiobutton(botons_direccio, text='Avall del pla', variable=direccio_var, value='avall').pack(side='left')

    boto_calcular = ttk.Button(camp_entrada, text='Calcula', command=lambda: processar_càlculs(vars))
    boto_calcular.grid(column=0, row=5, columnspan=3, pady=(12, 0))

    # RESULTATS
    camp_resultats = ttk.LabelFrame(contenidor, text='Resultats', padding=14)
    camp_resultats.grid(column=0, row=2, sticky='nsew', pady=(8, 10))

    pes_valor = tk.StringVar(value='0.00 N')
    parallel_valor = tk.StringVar(value='0.00 N')
    perpendicular_valor = tk.StringVar(value='0.00 N')
    normal_valor = tk.StringVar(value='0.00 N')
    fregament_valor = tk.StringVar(value='0.00 N')
    resultant_valor = tk.StringVar(value='0.00 N')
    acceleracio_valor = tk.StringVar(value='0.000 m/s²')
    acceleracio_sentit = tk.StringVar(value='Sense direcció')

    etiquetes = [
        ('Pes', pes_valor),
        ('Component paral·lela', parallel_valor),
        ('Component perpendicular', perpendicular_valor),
        ('Força normal', normal_valor),
        ('Força de fregament', fregament_valor),
        ('Força resultant', resultant_valor),
        ('Acceleració', acceleracio_valor),
        ('Sentit acceleració', acceleracio_sentit),
    ]

    for index, (text, var) in enumerate(etiquetes):
        ttk.Label(camp_resultats, text=f'{text}:').grid(column=0, row=index, sticky='w', pady=4)
        ttk.Label(camp_resultats, textvariable=var, foreground='#0f766e').grid(column=1, row=index, sticky='e', pady=4)

    # ESQUEMA DEL PLA
    camp_esquema = ttk.LabelFrame(contenidor, text='Esquema del pla', padding=14)
    camp_esquema.grid(column=1, row=1, rowspan=2, sticky='nsew', padx=(12, 0))

    canvas = tk.Canvas(camp_esquema, width=420, height=480, bg='#f8fafc', highlightthickness=0)
    canvas.pack(fill='both', expand=True)

    vars = {
        'root': root,
        'massa': massa_var,
        'angle': angle_var,
        'coef_fregament': coef_var,
        'força_externa': força_var,
        'direccio': direccio_var,
        'pes_valor': pes_valor,
        'parallel_valor': parallel_valor,
        'perpendicular_valor': perpendicular_valor,
        'normal_valor': normal_valor,
        'fregament_valor': fregament_valor,
        'resultant_valor': resultant_valor,
        'acceleracio_valor': acceleracio_valor,
        'acceleracio_sentit': acceleracio_sentit,
        'canvas': canvas,
    }

    dibuixar_plano(canvas, 30)

    return root


if __name__ == '__main__':
    finestra = crear_interficie()
    finestra.mainloop()
