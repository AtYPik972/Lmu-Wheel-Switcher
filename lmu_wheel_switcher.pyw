import json, os, shutil, subprocess, sys, time, webbrowser
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog
import tkinter as tk
import customtkinter as ctk

APP_NAME = "LMU Wheel Switcher"
STEAM_APP_ID = "2399420"  # a verifier
TARGET_FILE = "direct input.json"
APP_DIR = Path(__file__).resolve().parent
ICON_FILE = APP_DIR / "icone.ico"
DATA_DIR = Path(os.getenv("APPDATA", Path.home())) / "LMUWheelSwitcher"
PROFILES_DIR = DATA_DIR / "profiles"
BACKUP_DIR = DATA_DIR / "backups"
CONFIG_FILE = DATA_DIR / "config.json"
for d in (PROFILES_DIR, BACKUP_DIR):
    d.mkdir(parents=True, exist_ok=True)

# --- Palette "paddock" (clair, sombre) ---
ORANGE = ("#FF7A1A", "#FF8A33")
ORANGE_HOVER = ("#E56500", "#FF9F52")
OCEAN = ("#1E88C8", "#2A9AE0")
OCEAN_HOVER = ("#166FA3", "#4DB0F0")
MINT = ("#3DDC97", "#4EE6A5")
MINT_HOVER = ("#2BC081", "#6FF0BA")
MINT_TEXT = ("#0B5E3C", "#0B3D2A")
CARD_BG = ("#FFF4E8", "#2B3440")
CARD_BORDER = ("#BFE9D6", "#3A4A5C")
BG = ("#F3FBF7", "#1B222B")
ACTIVE = ("#1F9D63", "#4EE6A5")
GRAY_TEXT = ("gray35", "gray65")

LANGS = {
    "en": "English", "fr": "Français", "de": "Deutsch", "es": "Español",
    "it": "Italiano", "nl": "Nederlands", "pt": "Português (Brasil)",
    "pl": "Polski", "ja": "日本語", "zh": "简体中文",
}

# Ordre des textes : en, fr, de, es, it, nl, pt, pl, ja, zh
T = {
    "my_wheels": (
        "My wheels", "Mes volants", "Meine Lenkräder", "Mis volantes",
        "I miei volanti", "Mijn stuurwielen", "Meus volantes",
        "Moje kierownice", "マイハンドル", "我的方向盘"),
    "add": (
        "+ Add a wheel", "+ Ajouter un volant", "+ Lenkrad hinzufügen",
        "+ Añadir un volante", "+ Aggiungi un volante", "+ Stuurwiel toevoegen",
        "+ Adicionar volante", "+ Dodaj kierownicę", "+ ハンドルを追加",
        "+ 添加方向盘"),
    "game_dir": (
        "Game folder", "Dossier du jeu", "Spielordner", "Carpeta del juego",
        "Cartella del gioco", "Spelmap", "Pasta do jogo", "Folder gry",
        "ゲームフォルダ", "游戏文件夹"),
    "launch": (
        "Launch the game after applying", "Lancer le jeu après application",
        "Spiel nach dem Anwenden starten", "Iniciar el juego tras aplicar",
        "Avvia il gioco dopo l'applicazione", "Start het spel na toepassen",
        "Iniciar o jogo após aplicar", "Uruchom grę po zastosowaniu",
        "適用後にゲームを起動", "应用后启动游戏"),
    "apply": (
        "APPLY", "APPLIQUER", "ANWENDEN", "APLICAR", "APPLICA", "TOEPASSEN",
        "APLICAR", "ZASTOSUJ", "適用", "应用"),
    "dark": (
        "Dark", "Sombre", "Dunkel", "Oscuro", "Scuro", "Donker", "Escuro",
        "Ciemny", "ダーク", "深色"),
    "active_wheel": (
        "Active wheel: {}", "Volant actif : {}", "Aktives Lenkrad: {}",
        "Volante activo: {}", "Volante attivo: {}", "Actief stuurwiel: {}",
        "Volante ativo: {}", "Aktywna kierownica: {}", "使用中: {}",
        "当前方向盘:{}"),
    "none_applied": (
        "No wheel applied", "Aucun volant appliqué", "Kein Lenkrad angewendet",
        "Ningún volante aplicado", "Nessun volante applicato",
        "Geen stuurwiel toegepast", "Nenhum volante aplicado",
        "Nie zastosowano kierownicy", "未適用", "未应用方向盘"),
    "empty": (
        "No wheel yet.\nSet up your wheel in the game, close the game,\n"
        "then click \"+ Add a wheel\".",
        "Aucun volant pour l'instant.\nRègle ton volant dans le jeu, ferme le jeu,\n"
        "puis clique sur « + Ajouter un volant ».",
        "Noch kein Lenkrad.\nStelle dein Lenkrad im Spiel ein, schließe das Spiel,\n"
        "und klicke dann auf „+ Lenkrad hinzufügen“.",
        "Aún no hay volantes.\nConfigura tu volante en el juego, cierra el juego\n"
        "y pulsa «+ Añadir un volante».",
        "Nessun volante per ora.\nConfigura il volante nel gioco, chiudi il gioco,\n"
        "poi clicca su «+ Aggiungi un volante».",
        "Nog geen stuurwiel.\nStel je stuurwiel in het spel in, sluit het spel\n"
        "en klik op \"+ Stuurwiel toevoegen\".",
        "Nenhum volante ainda.\nConfigure o volante no jogo, feche o jogo\n"
        "e clique em \"+ Adicionar volante\".",
        "Brak kierownic.\nSkonfiguruj kierownicę w grze, zamknij grę,\n"
        "potem kliknij „+ Dodaj kierownicę”.",
        "ハンドルがまだありません。\nゲーム内で設定し、ゲームを閉じてから\n"
        "「+ ハンドルを追加」をクリックしてください。",
        "还没有方向盘。\n请先在游戏中设置方向盘,关闭游戏,\n"
        "然后点击“+ 添加方向盘”。"),
    "save": (
        "Save my settings", "Sauvegarder mes réglages",
        "Meine Einstellungen speichern", "Guardar mis ajustes",
        "Salva le mie impostazioni", "Mijn instellingen opslaan",
        "Salvar minhas configurações", "Zapisz moje ustawienia",
        "設定を保存", "保存我的设置"),
    "rename": (
        "Rename", "Renommer", "Umbenennen", "Renombrar", "Rinomina",
        "Hernoemen", "Renomear", "Zmień nazwę", "名前変更", "重命名"),
    "delete": (
        "Delete", "Supprimer", "Löschen", "Eliminar", "Elimina",
        "Verwijderen", "Excluir", "Usuń", "削除", "删除"),
    "active_tag": (
        "● ACTIVE", "● ACTIF", "● AKTIV", "● ACTIVO", "● ATTIVO",
        "● ACTIEF", "● ATIVO", "● AKTYWNA", "● 使用中", "● 当前"),
    "updated": (
        "Updated: {}", "Mis à jour : {}", "Aktualisiert: {}",
        "Actualizado: {}", "Aggiornato: {}", "Bijgewerkt: {}",
        "Atualizado: {}", "Zaktualizowano: {}", "更新日時: {}", "更新于:{}"),
    "no_settings": (
        "no settings saved", "aucun réglage enregistré",
        "keine Einstellungen gespeichert", "sin ajustes guardados",
        "nessuna impostazione salvata", "geen instellingen opgeslagen",
        "sem configurações salvas", "brak zapisanych ustawień",
        "設定が未保存", "尚未保存设置"),
    "choose_dir_title": (
        "Choose the \"Le Mans Ultimate\" folder",
        "Choisis le dossier « Le Mans Ultimate »",
        "Wähle den Ordner „Le Mans Ultimate“",
        "Elige la carpeta «Le Mans Ultimate»",
        "Scegli la cartella «Le Mans Ultimate»",
        "Kies de map \"Le Mans Ultimate\"",
        "Escolha a pasta \"Le Mans Ultimate\"",
        "Wybierz folder „Le Mans Ultimate”",
        "「Le Mans Ultimate」フォルダを選択",
        "选择“Le Mans Ultimate”文件夹"),
    "need_dir": (
        "Please set the game folder first.",
        "Indique d'abord le dossier du jeu.",
        "Bitte zuerst den Spielordner angeben.",
        "Indica primero la carpeta del juego.",
        "Indica prima la cartella del gioco.",
        "Geef eerst de spelmap op.",
        "Indique primeiro a pasta do jogo.",
        "Najpierw wskaż folder gry.",
        "先にゲームフォルダを指定してください。",
        "请先指定游戏文件夹。"),
    "game_open": (
        "The game is running. Close it first, otherwise it would overwrite the changes.",
        "Le jeu est ouvert. Ferme-le avant de continuer, sinon il écraserait les changements.",
        "Das Spiel läuft. Schließe es zuerst, sonst überschreibt es die Änderungen.",
        "El juego está abierto. Ciérralo antes de continuar, o sobrescribiría los cambios.",
        "Il gioco è aperto. Chiudilo prima di continuare, altrimenti sovrascriverebbe le modifiche.",
        "Het spel is geopend. Sluit het eerst, anders overschrijft het de wijzigingen.",
        "O jogo está aberto. Feche-o antes de continuar, ou ele sobrescreverá as alterações.",
        "Gra jest uruchomiona. Zamknij ją, inaczej nadpisze zmiany.",
        "ゲームが起動中です。変更が上書きされないよう、先に閉じてください。",
        "游戏正在运行。请先关闭,否则更改会被覆盖。"),
    "ask_name": (
        "Wheel name (e.g. GT3, LMP):", "Nom du volant (ex: GT3, LMP) :",
        "Name des Lenkrads (z. B. GT3, LMP):", "Nombre del volante (ej.: GT3, LMP):",
        "Nome del volante (es. GT3, LMP):", "Naam van het stuurwiel (bijv. GT3, LMP):",
        "Nome do volante (ex.: GT3, LMP):", "Nazwa kierownicy (np. GT3, LMP):",
        "ハンドル名(例: GT3, LMP):", "方向盘名称(例如 GT3、LMP):"),
    "bad_name": (
        "Empty or already used name.", "Nom vide ou déjà utilisé.",
        "Name leer oder bereits vergeben.", "Nombre vacío o ya utilizado.",
        "Nome vuoto o già in uso.", "Naam leeg of al in gebruik.",
        "Nome vazio ou já usado.", "Nazwa pusta lub już użyta.",
        "名前が空か、すでに使われています。", "名称为空或已被使用。"),
    "ask_save_now": (
        "Save the game's current settings into \"{}\"?",
        "Enregistrer les réglages actuels du jeu dans « {} » ?",
        "Die aktuellen Spieleinstellungen in „{}“ speichern?",
        "¿Guardar los ajustes actuales del juego en «{}»?",
        "Salvare le impostazioni attuali del gioco in «{}»?",
        "De huidige spelinstellingen opslaan in \"{}\"?",
        "Salvar as configurações atuais do jogo em \"{}\"?",
        "Zapisać bieżące ustawienia gry w „{}”?",
        "ゲームの現在の設定を「{}」に保存しますか?",
        "将游戏当前设置保存到“{}”吗?"),
    "file_missing": (
        "File not found:\n{}\nLaunch the game once to create it.",
        "Fichier introuvable :\n{}\nLance le jeu une fois pour le créer.",
        "Datei nicht gefunden:\n{}\nStarte das Spiel einmal, um sie zu erstellen.",
        "Archivo no encontrado:\n{}\nInicia el juego una vez para crearlo.",
        "File non trovato:\n{}\nAvvia il gioco una volta per crearlo.",
        "Bestand niet gevonden:\n{}\nStart het spel één keer om het te maken.",
        "Arquivo não encontrado:\n{}\nInicie o jogo uma vez para criá-lo.",
        "Nie znaleziono pliku:\n{}\nUruchom grę raz, aby go utworzyć.",
        "ファイルが見つかりません:\n{}\nゲームを一度起動して作成してください。",
        "找不到文件:\n{}\n请先启动一次游戏以创建它。"),
    "ask_replace": (
        "Replace the settings of \"{}\" with those currently in the game?",
        "Remplacer les réglages de « {} » par ceux actuellement dans le jeu ?",
        "Die Einstellungen von „{}“ durch die aktuellen des Spiels ersetzen?",
        "¿Reemplazar los ajustes de «{}» por los actuales del juego?",
        "Sostituire le impostazioni di «{}» con quelle attuali del gioco?",
        "De instellingen van \"{}\" vervangen door die in het spel?",
        "Substituir as configurações de \"{}\" pelas atuais do jogo?",
        "Zastąpić ustawienia „{}” bieżącymi ustawieniami z gry?",
        "「{}」の設定をゲームの現在の設定で置き換えますか?",
        "用游戏当前的设置替换“{}”的设置吗?"),
    "new_name": (
        "New name:", "Nouveau nom :", "Neuer Name:", "Nuevo nombre:",
        "Nuovo nome:", "Nieuwe naam:", "Novo nome:", "Nowa nazwa:",
        "新しい名前:", "新名称:"),
    "ask_delete": (
        "Delete \"{}\"?", "Supprimer « {} » ?", "„{}“ löschen?",
        "¿Eliminar «{}»?", "Eliminare «{}»?", "\"{}\" verwijderen?",
        "Excluir \"{}\"?", "Usunąć „{}”?", "「{}」を削除しますか?",
        "删除“{}”吗?"),
    "pick_first": (
        "Click a wheel first.", "Clique d'abord sur un volant.",
        "Klicke zuerst auf ein Lenkrad.", "Haz clic primero en un volante.",
        "Clicca prima su un volante.", "Klik eerst op een stuurwiel.",
        "Clique primeiro em um volante.", "Najpierw kliknij kierownicę.",
        "先にハンドルをクリックしてください。", "请先点击一个方向盘。"),
    "no_settings_msg": (
        "This wheel has no settings yet. Click \"Save my settings\".",
        "Ce volant n'a pas encore de réglages. Clique sur « Sauvegarder mes réglages ».",
        "Dieses Lenkrad hat noch keine Einstellungen. Klicke auf „Meine Einstellungen speichern“.",
        "Este volante aún no tiene ajustes. Pulsa «Guardar mis ajustes».",
        "Questo volante non ha ancora impostazioni. Clicca su «Salva le mie impostazioni».",
        "Dit stuurwiel heeft nog geen instellingen. Klik op \"Mijn instellingen opslaan\".",
        "Este volante ainda não tem configurações. Clique em \"Salvar minhas configurações\".",
        "Ta kierownica nie ma jeszcze ustawień. Kliknij „Zapisz moje ustawienia”.",
        "このハンドルにはまだ設定がありません。「設定を保存」をクリックしてください。",
        "此方向盘还没有设置。请点击“保存我的设置”。"),
    "applied": (
        "Wheel \"{}\" applied.", "Volant « {} » appliqué.",
        "Lenkrad „{}“ angewendet.", "Volante «{}» aplicado.",
        "Volante «{}» applicato.", "Stuurwiel \"{}\" toegepast.",
        "Volante \"{}\" aplicado.", "Zastosowano kierownicę „{}”.",
        "「{}」を適用しました。", "已应用方向盘“{}”。"),
    "language": (
        "Language", "Langue", "Sprache", "Idioma", "Lingua", "Taal",
        "Idioma", "Język", "言語", "语言"),
}
CODES = list(LANGS)

def load_config():
    try:
        cfg = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    except Exception:
        cfg = {}
    cfg.setdefault("game_dir", "")
    cfg.setdefault("active", "")
    cfg.setdefault("theme", "dark")
    cfg.setdefault("launch", False)
    cfg.setdefault("profiles", [])
    cfg.setdefault("lang", "fr")
    return cfg

def save_config(cfg):
    CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False),
                           encoding="utf-8")

def find_game_dir():
    roots = []
    for drive in "CDEFGH":
        roots += [Path(f"{drive}:/Program Files (x86)/Steam"),
                  Path(f"{drive}:/Program Files/Steam"),
                  Path(f"{drive}:/Steam"),
                  Path(f"{drive}:/SteamLibrary")]
    for r in roots:
        p = r / "steamapps" / "common" / "Le Mans Ultimate"
        if p.exists():
            return str(p)
    return ""

def game_running():
    try:
        out = subprocess.run(["tasklist"], capture_output=True, text=True,
                             creationflags=0x08000000).stdout.lower()
        return "le mans ultimate.exe" in out
    except Exception:
        return False

FONT = "Segoe UI"

def font(size=13, bold=False):
    return ctk.CTkFont(family=FONT, size=size,
                       weight="bold" if bold else "normal")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.cfg = load_config()
        ctk.set_appearance_mode(self.cfg.get("theme", "dark"))
        ctk.set_default_color_theme("dark-blue")
        self.title(APP_NAME)
        self.geometry("600x740")
        self.minsize(520, 600)
        self.configure(fg_color=BG)
        self.set_icon()
        if not self.cfg.get("game_dir") or not Path(self.cfg["game_dir"]).exists():
            self.cfg["game_dir"] = find_game_dir()
            save_config(self.cfg)
        self.selected = self.cfg.get("active", "")
        self.build()
        self.refresh()
        if not self.cfg["game_dir"]:
            self.after(300, self.choose_game_dir)

    def set_icon(self):
        try:
            if ICON_FILE.exists():
                self.after(200, lambda: self.iconbitmap(str(ICON_FILE)))
        except Exception:
            pass

    # ---------- textes ----------
    def t(self, key, *args):
        lang = self.cfg.get("lang", "fr")
        i = CODES.index(lang) if lang in CODES else 1
        s = T[key][i]
        return s.format(*args) if args else s

    # ---------- chemins ----------
    def target_path(self):
        return Path(self.cfg["game_dir"]) / "UserData" / "player" / TARGET_FILE

    def profile_path(self, name):
        return PROFILES_DIR / f"{name}.json"

    # ---------- interface ----------
    def rebuild(self):
        for w in self.winfo_children():
            w.destroy()
        self.build()
        self.refresh()

    def draw_checker(self, parent):
        """Bande de damier noir et blanc (en-tête uniquement)."""
        size = 12
        cols = 80
        canvas = tk.Canvas(parent, height=size * 2, highlightthickness=0,
                           bd=0, bg="#FFFFFF")
        canvas.pack(fill="x")
        for row in range(2):
            for col in range(cols):
                color = "#111111" if (row + col) % 2 == 0 else "#FFFFFF"
                canvas.create_rectangle(col * size, row * size,
                                        (col + 1) * size, (row + 1) * size,
                                        fill=color, outline=color)

    def build(self):
        top = ctk.CTkFrame(self, corner_radius=0, fg_color=ORANGE)
        top.pack(fill="x")
        self.draw_checker(top)
        header = ctk.CTkFrame(top, height=64, corner_radius=0,
                              fg_color="transparent")
        header.pack(fill="x")
        ctk.CTkLabel(header, text="🏁  " + APP_NAME,
                     font=font(22, True),
                     text_color="white").pack(side="left", padx=18, pady=14)
        self.theme_switch = ctk.CTkSwitch(
            header, text="🌙 " + self.t("dark"), text_color="white",
            font=font(13), command=self.toggle_theme,
            progress_color=OCEAN, button_color="white",
            button_hover_color="#EEEEEE")
        self.theme_switch.pack(side="right", padx=(8, 18))
        if self.cfg.get("theme", "dark") == "dark":
            self.theme_switch.select()
        self.lang_menu = ctk.CTkOptionMenu(
            header, values=list(LANGS.values()), width=160, corner_radius=20,
            fg_color=OCEAN, button_color=OCEAN_HOVER,
            button_hover_color=OCEAN_HOVER, text_color="white",
            font=font(13), dropdown_font=font(13),
            command=self.change_lang)
        self.lang_menu.set(LANGS.get(self.cfg.get("lang", "fr"), "Français"))
        self.lang_menu.pack(side="right", padx=4)

        self.status = ctk.CTkLabel(self, text="", anchor="w", font=font(14, True),
                                   text_color=OCEAN)
        self.status.pack(fill="x", padx=22, pady=(12, 0))

        self.list_frame = ctk.CTkScrollableFrame(
            self, label_text="🏎️  " + self.t("my_wheels"),
            label_font=font(14, True), label_text_color="white",
            label_fg_color=OCEAN, corner_radius=22,
            fg_color=("#FFFFFF", "#222B36"))
        self.list_frame.pack(fill="both", expand=True, padx=16, pady=10)

        bar = ctk.CTkFrame(self, fg_color="transparent")
        bar.pack(fill="x", padx=16)
        ctk.CTkButton(bar, text=self.t("add"), height=42, corner_radius=21,
                      font=font(13, True), fg_color=OCEAN,
                      hover_color=OCEAN_HOVER,
                      command=self.add_profile).pack(side="left", expand=True,
                                                     fill="x", padx=(0, 6))
        ctk.CTkButton(bar, text="📁 " + self.t("game_dir"), height=42,
                      corner_radius=21, font=font(13), fg_color="gray50",
                      hover_color="gray35",
                      command=self.choose_game_dir).pack(side="left", padx=(6, 0))

        self.launch_var = ctk.BooleanVar(value=self.cfg.get("launch", False))
        ctk.CTkCheckBox(self, text="🚦 " + self.t("launch"), font=font(13),
                        variable=self.launch_var, fg_color=ORANGE,
                        hover_color=ORANGE_HOVER, corner_radius=10,
                        command=self.save_launch).pack(anchor="w", padx=22,
                                                       pady=(12, 4))
        self.apply_btn = ctk.CTkButton(
            self, text="🔥 " + self.t("apply"), height=56, corner_radius=28,
            font=font(18, True), fg_color=ORANGE, hover_color=ORANGE_HOVER,
            text_color="white", command=self.apply)
        self.apply_btn.pack(fill="x", padx=16, pady=(4, 16))

    def refresh(self):
        for w in self.list_frame.winfo_children():
            w.destroy()
        profiles = self.cfg["profiles"]
        if not profiles:
            ctk.CTkLabel(self.list_frame, text="🏁\n" + self.t("empty"),
                         font=font(13), justify="center").pack(pady=40)
        for name in profiles:
            self.card(name)
        act = self.cfg.get("active", "")
        self.status.configure(
            text=("✅ " + self.t("active_wheel", act)) if act
            else ("🛞 " + self.t("none_applied")))

    def card(self, name):
        is_sel = name == self.selected
        is_act = name == self.cfg.get("active")
        card = ctk.CTkFrame(self.list_frame, corner_radius=22, border_width=3,
                            fg_color=CARD_BG,
                            border_color=ORANGE if is_sel else CARD_BORDER)
        card.pack(fill="x", padx=6, pady=7)
        top = ctk.CTkFrame(card, fg_color="transparent")
        top.pack(fill="x", padx=14, pady=(12, 2))
        ctk.CTkLabel(top, text="🏎️ " + name,
                     font=font(18, True)).pack(side="left")
        if is_act:
            ctk.CTkLabel(top, text=self.t("active_tag"), text_color=MINT_TEXT,
                         fg_color=MINT, corner_radius=12, font=font(12, True),
                         padx=10, pady=2).pack(side="right")
        p = self.profile_path(name)
        when = (datetime.fromtimestamp(p.stat().st_mtime).strftime("%d/%m/%Y %H:%M")
                if p.exists() else self.t("no_settings"))
        ctk.CTkLabel(card, text="🕒 " + self.t("updated", when), anchor="w",
                     font=font(12), text_color=GRAY_TEXT
                     ).pack(fill="x", padx=14)
        btns = ctk.CTkFrame(card, fg_color="transparent")
        btns.pack(fill="x", padx=14, pady=(8, 12))
        specs = (
            ("💾 " + self.t("save"), OCEAN, OCEAN_HOVER, "white",
             lambda n=name: self.capture(n)),
            ("✏️ " + self.t("rename"), MINT, MINT_HOVER, MINT_TEXT,
             lambda n=name: self.rename(n)),
            ("🗑️ " + self.t("delete"), ORANGE, ORANGE_HOVER, "white",
             lambda n=name: self.delete(n)),
        )
        for txt, fg, hv, tc, cmd in specs:
            ctk.CTkButton(btns, text=txt, height=32, corner_radius=16,
                          font=font(12, True), fg_color=fg, hover_color=hv,
                          text_color=tc, command=cmd
                          ).pack(side="left", padx=(0, 6))
        for w in (card, top):
            w.bind("<Button-1>", lambda e, n=name: self.select(n))

    # ---------- actions ----------
    def change_lang(self, label):
        for code, text in LANGS.items():
            if text == label:
                self.cfg["lang"] = code
                save_config(self.cfg)
                break
        self.rebuild()

    def select(self, name):
        self.selected = name
        self.refresh()

    def toggle_theme(self):
        mode = "dark" if self.theme_switch.get() else "light"
        ctk.set_appearance_mode(mode)
        self.cfg["theme"] = mode
        save_config(self.cfg)

    def save_launch(self):
        self.cfg["launch"] = self.launch_var.get()
        save_config(self.cfg)

    def choose_game_dir(self):
        d = filedialog.askdirectory(title=self.t("choose_dir_title"))
        if d:
            self.cfg["game_dir"] = d
            save_config(self.cfg)

    def check_ready(self):
        if not self.cfg["game_dir"]:
            messagebox.showwarning(APP_NAME, self.t("need_dir"))
            return False
        if game_running():
            messagebox.showwarning(APP_NAME, self.t("game_open"))
            return False
        return True

    @staticmethod
    def clean(name):
        return "".join(c for c in name if c not in '\\/:*?"<>|').strip()

    def add_profile(self):
        name = simpledialog.askstring(APP_NAME, self.t("ask_name"))
        if not name:
            return
        name = self.clean(name)
        if not name or name in self.cfg["profiles"]:
            messagebox.showinfo(APP_NAME, self.t("bad_name"))
            return
        self.cfg["profiles"].append(name)
        save_config(self.cfg)
        if self.check_ready() and self.target_path().exists():
            if messagebox.askyesno(APP_NAME, self.t("ask_save_now", name)):
                self.capture(name, ask=False)
        self.selected = name
        self.refresh()

    def capture(self, name, ask=True):
        if not self.check_ready():
            return
        t = self.target_path()
        if not t.exists():
            messagebox.showerror(APP_NAME, self.t("file_missing", t))
            return
        if ask and not messagebox.askyesno(APP_NAME, self.t("ask_replace", name)):
            return
        shutil.copy2(t, self.profile_path(name))
        self.refresh()

    def rename(self, name):
        new = simpledialog.askstring(APP_NAME, self.t("new_name"),
                                     initialvalue=name)
        if not new:
            return
        new = self.clean(new)
        if not new or new == name or new in self.cfg["profiles"]:
            return
        if self.profile_path(name).exists():
            self.profile_path(name).rename(self.profile_path(new))
        i = self.cfg["profiles"].index(name)
        self.cfg["profiles"][i] = new
        if self.cfg.get("active") == name:
            self.cfg["active"] = new
        if self.selected == name:
            self.selected = new
        save_config(self.cfg)
        self.refresh()

    def delete(self, name):
        if not messagebox.askyesno(APP_NAME, self.t("ask_delete", name)):
            return
        self.profile_path(name).unlink(missing_ok=True)
        self.cfg["profiles"].remove(name)
        if self.cfg.get("active") == name:
            self.cfg["active"] = ""
        if self.selected == name:
            self.selected = ""
        save_config(self.cfg)
        self.refresh()

    def apply(self):
        name = self.selected
        if not name:
            messagebox.showinfo(APP_NAME, self.t("pick_first"))
            return
        if not self.check_ready():
            return
        src = self.profile_path(name)
        if not src.exists():
            messagebox.showinfo(APP_NAME, self.t("no_settings_msg"))
            return
        t = self.target_path()
        t.parent.mkdir(parents=True, exist_ok=True)
        if t.exists():
            stamp = time.strftime("%Y%m%d-%H%M%S")
            shutil.copy2(t, BACKUP_DIR / f"{stamp}-{TARGET_FILE}")
            for old in sorted(BACKUP_DIR.glob("*"))[:-20]:
                old.unlink(missing_ok=True)
        shutil.copy2(src, t)
        self.cfg["active"] = name
        save_config(self.cfg)
        self.refresh()
        if self.launch_var.get():
            webbrowser.open(f"steam://rungameid/{STEAM_APP_ID}")
        else:
            messagebox.showinfo(APP_NAME, self.t("applied", name))

if __name__ == "__main__":
    App().mainloop()