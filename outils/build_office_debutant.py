# -*- coding: utf-8 -*-
"""
Genere les deux livrables de la version debutant, dans livrables_debutants/ :

    python build_office_debutant.py

Produit :
  - Dossier-Buvart-Distribution.docx  (a partir de 01-cahier-des-charges.md
    et 02-faits-dimensions-modeles.md), en Times New Roman, sobre.
  - Expose-Buvart-Distribution.pptx  (a partir de 03-expose.md), fond blanc,
    peu de texte par diapositive.

Bibliotheques necessaires :  pip install python-docx python-pptx
"""

import re
from pathlib import Path

from PIL import Image

from docx import Document
from docx.shared import Pt as DocxPt, Cm, Inches as DocxInches, RGBColor as DocxRGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = Path(__file__).resolve().parent.parent

FICHIER_CDC = BASE_DIR / "01-cahier-des-charges.md"
FICHIER_FAITS = BASE_DIR / "02-faits-dimensions-modeles.md"
FICHIER_DIAPOS = BASE_DIR / "03-expose.md"

FICHIER_DOCX = BASE_DIR / "Dossier-Buvart-Distribution.docx"
FICHIER_PPTX = BASE_DIR / "Expose-Buvart-Distribution.pptx"

NOIR = (0x00, 0x00, 0x00)
GRIS = (0x40, 0x40, 0x40)
POLICE = "Times New Roman"

NOMS_GROUPE = "NGUEA ELAME Marsile-Vidhal et KAMGANG SAKUE Ralph Braiton"
DATE_PASSAGE = "11 décembre 2026"

# Couleurs du theme PowerPoint : bleu-nuit + or, sur fond blanc (inspire d'un
# rapport de style universitaire sobre : liseres, kickers, cartes ponctuelles)
PPT_PRINCIPAL = (0x1C, 0x3A, 0x5E)
PPT_ACCENT = (0xC2, 0x98, 0x3B)
PPT_TEXTE = (0x33, 0x33, 0x33)
PPT_BLANC = (0xFF, 0xFF, 0xFF)
PPT_GRIS_DOUX = (0x8A, 0x8A, 0x8A)
PPT_BORDURE_CARTE = (0xD9, 0xD9, 0xD9)


def lire_texte(chemin):
    with open(chemin, "r", encoding="utf-8-sig") as fichier:
        return fichier.read()


# ---------------------------------------------------------------------------
# WORD : conversion markdown -> docx, en Times New Roman, sans couleur
# ---------------------------------------------------------------------------

TOKEN_MARKDOWN = re.compile(r"(\*\*.+?\*\*)")


def ajouter_runs(paragraphe, texte):
    position = 0
    for correspondance in TOKEN_MARKDOWN.finditer(texte):
        if correspondance.start() > position:
            morceau = texte[position:correspondance.start()]
            if morceau:
                run = paragraphe.add_run(morceau)
                run.font.name = POLICE
        token = correspondance.group(0)
        run = paragraphe.add_run(token[2:-2])
        run.bold = True
        run.font.name = POLICE
        position = correspondance.end()
    if position < len(texte):
        morceau = texte[position:]
        if morceau:
            run = paragraphe.add_run(morceau)
            run.font.name = POLICE


def diviser_ligne_tableau(ligne):
    contenu = ligne.strip()
    if contenu.startswith("|"):
        contenu = contenu[1:]
    if contenu.endswith("|"):
        contenu = contenu[:-1]
    return [c.strip() for c in contenu.split("|")]


def est_separateur_tableau(cellules):
    if not cellules:
        return False
    return all(re.match(r"^:?-{2,}:?$", c) for c in cellules if c)


def ajouter_bords_tableau(table):
    tbl_pr = table._tbl.tblPr
    bords = OxmlElement("w:tblBorders")
    for nom in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        bord = OxmlElement("w:%s" % nom)
        bord.set(qn("w:val"), "single")
        bord.set(qn("w:sz"), "4")
        bord.set(qn("w:color"), "000000")
        bords.append(bord)
    tbl_pr.append(bords)


def ajouter_tableau(doc, lignes):
    rangees = []
    for ligne in lignes:
        cellules = diviser_ligne_tableau(ligne)
        if est_separateur_tableau(cellules):
            continue
        rangees.append(cellules)
    if not rangees:
        return
    nb_col = max(len(r) for r in rangees)
    table = doc.add_table(rows=1, cols=nb_col)
    try:
        table.style = "Table Grid"
    except KeyError:
        pass
    ajouter_bords_tableau(table)

    entete = rangees[0]
    for col in range(nb_col):
        texte = entete[col] if col < len(entete) else ""
        cellule = table.rows[0].cells[col]
        cellule.text = ""
        p = cellule.paragraphs[0]
        run = p.add_run(texte.replace("**", ""))
        run.bold = True
        run.font.name = POLICE
        run.font.size = DocxPt(11)

    for rangee in rangees[1:]:
        cellules_row = table.add_row().cells
        for col in range(nb_col):
            texte = rangee[col] if col < len(rangee) else ""
            cellule = cellules_row[col]
            cellule.text = ""
            p = cellule.paragraphs[0]
            ajouter_runs(p, texte)
            for run in p.runs:
                run.font.size = DocxPt(11)


def ajouter_image_docx(doc, chemin_relatif, legende):
    chemin = BASE_DIR / chemin_relatif
    if chemin.exists():
        doc.add_picture(str(chemin), width=DocxInches(5.5))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(legende)
    run.italic = True
    run.font.name = POLICE
    run.font.size = DocxPt(10)


def convertir_markdown(doc, lignes, premier_titre_est_h1=True):
    index = 0
    saute_premier = False
    while index < len(lignes):
        ligne = lignes[index]
        texte = ligne.strip()

        if not texte:
            index += 1
            continue

        m_image = re.match(r"^!\[(.*?)\]\((.*?)\)$", texte)
        if m_image:
            ajouter_image_docx(doc, m_image.group(2), m_image.group(1))
            index += 1
            continue

        m_titre = re.match(r"^(#{1,3})\s+(.*)$", texte)
        if m_titre:
            niveau = len(m_titre.group(1))
            if premier_titre_est_h1 and niveau == 1 and not saute_premier:
                saute_premier = True
                index += 1
                continue
            titre = doc.add_heading("", level=niveau)
            ajouter_runs(titre, m_titre.group(2).strip())
            for run in titre.runs:
                run.font.color.rgb = DocxRGBColor(*NOIR)
                run.font.name = POLICE
            index += 1
            continue

        if texte.startswith("|"):
            lignes_tableau = []
            while index < len(lignes) and lignes[index].strip().startswith("|"):
                lignes_tableau.append(lignes[index].strip())
                index += 1
            ajouter_tableau(doc, lignes_tableau)
            continue

        m_puce = re.match(r"^-\s+(.*)$", texte)
        if m_puce:
            p = doc.add_paragraph(style="List Bullet")
            ajouter_runs(p, m_puce.group(1).strip())
            index += 1
            continue

        m_num = re.match(r"^(\d+)\.\s+(.*)$", texte)
        if m_num:
            p = doc.add_paragraph(style="List Number")
            ajouter_runs(p, m_num.group(2).strip())
            index += 1
            continue

        p = doc.add_paragraph()
        ajouter_runs(p, texte)
        index += 1


def preparer_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = POLICE
    normal.font.size = DocxPt(12)
    normal.paragraph_format.space_after = DocxPt(6)
    normal.paragraph_format.line_spacing = 1.15

    for nom, taille in [("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 12)]:
        try:
            style = doc.styles[nom]
        except KeyError:
            continue
        style.font.name = POLICE
        style.font.size = DocxPt(taille)
        style.font.bold = True
        style.font.color.rgb = DocxRGBColor(*NOIR)
        style.paragraph_format.space_before = DocxPt(12)
        style.paragraph_format.space_after = DocxPt(6)


def ajouter_page_de_garde(doc):
    for _ in range(4):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("MP5 SIGL — Projet Data Warehouse")
    run.font.name = POLICE
    run.font.size = DocxPt(13)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Cahier des charges — Buvart Distribution")
    run.bold = True
    run.font.name = POLICE
    run.font.size = DocxPt(24)

    doc.add_paragraph()
    doc.add_paragraph()
    for etiquette, valeur in [
        ("Groupe", NOMS_GROUPE),
        ("Date de passage", DATE_PASSAGE),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run("%s : " % etiquette)
        run.bold = True
        run.font.name = POLICE
        run.font.size = DocxPt(12)
        run = p.add_run(valeur)
        run.font.name = POLICE
        run.font.size = DocxPt(12)


def ajouter_pied_de_page(section):
    pied = section.footer
    p = pied.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Buvart Distribution — Projet Data Warehouse")
    run.font.name = POLICE
    run.font.size = DocxPt(9)


def construire_docx():
    doc = Document()
    preparer_styles(doc)

    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)
    ajouter_pied_de_page(section)

    ajouter_page_de_garde(doc)
    doc.add_page_break()

    convertir_markdown(doc, lire_texte(FICHIER_CDC).splitlines())
    doc.add_page_break()
    convertir_markdown(doc, lire_texte(FICHIER_FAITS).splitlines(), premier_titre_est_h1=False)

    doc.core_properties.title = "Cahier des charges — Buvart Distribution"
    doc.core_properties.author = "Groupe Buvart Distribution"
    doc.save(str(FICHIER_DOCX))
    print("Word cree :", FICHIER_DOCX)


# ---------------------------------------------------------------------------
# POWERPOINT : fond blanc, texte noir, peu de puces
# ---------------------------------------------------------------------------

def lire_diapositives():
    contenu = lire_texte(FICHIER_DIAPOS)
    diapos = []
    courante = None
    for ligne in contenu.splitlines():
        m_titre = re.match(r"^##\s+Slide:\s*(.*)$", ligne.strip())
        if m_titre:
            if courante:
                diapos.append(courante)
            courante = {"titre": m_titre.group(1).strip(), "puces": [], "notes": "", "image": None}
            continue
        if courante is None:
            continue
        texte = ligne.strip()
        if texte.startswith("- "):
            courante["puces"].append(texte[2:].strip())
        elif texte.startswith("Notes:"):
            courante["notes"] = texte[len("Notes:"):].strip()
        elif texte.startswith("Image:"):
            courante["image"] = texte[len("Image:"):].strip()
    if courante:
        diapos.append(courante)
    return diapos


def formater(run, taille, gras=False, couleur=NOIR, police="Calibri"):
    run.font.name = police
    run.font.size = Pt(taille)
    run.font.bold = gras
    run.font.color.rgb = RGBColor(*couleur)


KICKERS = {
    1: "PROBLÈME",
    2: "OBJECTIFS",
    3: "LE FAIT",
    4: "DIMENSIONS",
    5: "INDICATEURS",
    6: "MODÈLE ÉTOILE",
    7: "MODÈLE FLOCON",
    8: "POWER BI",
}

# Les diapos a mise en page "grille" (liste courte, enumerable -> cartes numerotees)
DIAPOS_GRILLE = {4, 5}


def ajouter_rectangle(slide, x, y, largeur, hauteur, couleur, bordure=None):
    forme = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, largeur, hauteur)
    forme.fill.solid()
    forme.fill.fore_color.rgb = RGBColor(*couleur)
    if bordure:
        forme.line.color.rgb = RGBColor(*bordure)
        forme.line.width = Pt(0.75)
    else:
        forme.line.fill.background()
    forme.shadow.inherit = False
    return forme


def ajouter_entete(slide, largeur, kicker_texte, titre_texte):
    ajouter_rectangle(slide, 0, 0, largeur, Pt(5), PPT_PRINCIPAL)

    if kicker_texte:
        boite_kicker = slide.shapes.add_textbox(Inches(0.65), Inches(0.32), Inches(10.5), Inches(0.3))
        p = boite_kicker.text_frame.paragraphs[0]
        run = p.add_run()
        run.text = kicker_texte
        formater(run, 13, gras=True, couleur=PPT_ACCENT)
        run.font.name = "Calibri"

    boite_titre = slide.shapes.add_textbox(Inches(0.6), Inches(0.58), Inches(11.5), Inches(0.65))
    cadre = boite_titre.text_frame
    cadre.word_wrap = True
    p = cadre.paragraphs[0]
    run = p.add_run()
    run.text = titre_texte
    formater(run, 29, gras=True, couleur=PPT_PRINCIPAL)

    ajouter_rectangle(slide, Inches(0.65), Inches(1.28), Inches(0.95), Pt(2.5), PPT_ACCENT)


def ajouter_pied_de_page_pptx(slide, numero, total):
    pied = slide.shapes.add_textbox(Inches(0.6), Inches(7.08), Inches(9.0), Inches(0.3))
    run = pied.text_frame.paragraphs[0].add_run()
    run.text = "Buvart Distribution — Projet Data Warehouse"
    formater(run, 10, couleur=PPT_GRIS_DOUX)

    numero_boite = slide.shapes.add_textbox(Inches(12.1), Inches(7.08), Inches(1.0), Inches(0.3))
    p_num = numero_boite.text_frame.paragraphs[0]
    p_num.alignment = PP_ALIGN.RIGHT
    run = p_num.add_run()
    run.text = "%d / %d" % (numero, total)
    formater(run, 10, couleur=PPT_GRIS_DOUX)


def ajouter_liste(slide, puces, x, y0, y1, largeur, taille=20):
    n = len(puces)
    if n == 0:
        return
    hauteur_dispo = y1 - y0
    pas = hauteur_dispo / n
    for i, puce in enumerate(puces):
        y = y0 + i * pas + pas / 2 - 0.35
        boite = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(largeur), Inches(0.7))
        cadre = boite.text_frame
        cadre.word_wrap = True
        cadre.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cadre.paragraphs[0]
        run_puce = p.add_run()
        run_puce.text = "▪  "
        formater(run_puce, taille, gras=True, couleur=PPT_ACCENT)
        run_texte = p.add_run()
        run_texte.text = puce
        formater(run_texte, taille, gras=False, couleur=PPT_TEXTE)


def ajouter_grille_cartes(slide, puces, x0, y0, x1, y1):
    n = len(puces)
    if n == 0:
        return
    colonnes = min(n, 3)
    lignes = -(-n // colonnes)
    gap = 0.22
    largeur_dispo = x1 - x0
    hauteur_dispo = y1 - y0
    largeur_carte = (largeur_dispo - gap * (colonnes - 1)) / colonnes
    hauteur_carte = min(1.9, (hauteur_dispo - gap * (lignes - 1)) / lignes)
    total_h = lignes * hauteur_carte + gap * (lignes - 1)
    y_debut = y0 + (hauteur_dispo - total_h) / 2

    for i, puce in enumerate(puces):
        ligne = i // colonnes
        colonne = i % colonnes
        elements_sur_ligne = min(colonnes, n - ligne * colonnes)
        decalage = (largeur_dispo - (elements_sur_ligne * largeur_carte + (elements_sur_ligne - 1) * gap)) / 2
        x = x0 + decalage + colonne * (largeur_carte + gap)
        y = y_debut + ligne * (hauteur_carte + gap)

        carte = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(largeur_carte), Inches(hauteur_carte))
        carte.fill.solid()
        carte.fill.fore_color.rgb = RGBColor(*PPT_BLANC)
        carte.line.color.rgb = RGBColor(*PPT_BORDURE_CARTE)
        carte.line.width = Pt(0.75)
        carte.shadow.inherit = False
        ajouter_rectangle(slide, Inches(x), Inches(y), Inches(largeur_carte), Pt(4), PPT_ACCENT)

        titre_carte, _, description = puce.partition(" : ")
        if not description:
            titre_carte, description = "%02d" % (i + 1), puce

        tf = carte.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Inches(0.2)
        tf.margin_right = Inches(0.18)
        tf.margin_top = Inches(0.12)
        tf.margin_bottom = Inches(0.1)

        p_num = tf.paragraphs[0]
        run_num = p_num.add_run()
        run_num.text = "%02d" % (i + 1)
        formater(run_num, 13, gras=True, couleur=PPT_ACCENT)

        p_titre = tf.add_paragraph()
        p_titre.space_before = Pt(2)
        run_titre = p_titre.add_run()
        run_titre.text = titre_carte
        formater(run_titre, 16, gras=True, couleur=PPT_PRINCIPAL)

        p_desc = tf.add_paragraph()
        p_desc.space_before = Pt(2)
        run_desc = p_desc.add_run()
        run_desc.text = description
        formater(run_desc, 13, gras=False, couleur=PPT_GRIS_DOUX)


def ajouter_image_cadree(slide, chemin_image, x0, y0, x1, y1):
    cadre_l, cadre_h = x1 - x0, y1 - y0
    cadre = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x0), Inches(y0), Inches(cadre_l), Inches(cadre_h))
    cadre.fill.solid()
    cadre.fill.fore_color.rgb = RGBColor(*PPT_BLANC)
    cadre.line.color.rgb = RGBColor(*PPT_BORDURE_CARTE)
    cadre.line.width = Pt(0.75)
    cadre.shadow.inherit = False
    if chemin_image.exists():
        marge = 0.3
        l_img = cadre_l - 2 * marge
        with Image.open(str(chemin_image)) as im:
            ratio = im.size[0] / im.size[1]
        h_img = l_img / ratio
        if h_img > cadre_h - 2 * marge:
            h_img = cadre_h - 2 * marge
            l_img = h_img * ratio
        x_img = x0 + (cadre_l - l_img) / 2
        y_img = y0 + (cadre_h - h_img) / 2
        slide.shapes.add_picture(str(chemin_image), Inches(x_img), Inches(y_img), width=Inches(l_img))


def ajouter_diapo_pleine_couleur(slide, largeur, hauteur, titre, kicker, sous_titre, pied_texte, sombre=True):
    ajouter_rectangle(slide, 0, 0, largeur, hauteur, PPT_PRINCIPAL)
    ajouter_rectangle(slide, 0, 0, largeur, Pt(5), PPT_ACCENT)
    ajouter_rectangle(slide, 0, hauteur - Pt(5), largeur, Pt(5), PPT_ACCENT)

    y = 2.5
    if kicker:
        boite = slide.shapes.add_textbox(Inches(1), Inches(y), Inches(11.3), Inches(0.4))
        p = boite.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = kicker.upper()
        formater(run, 14, gras=True, couleur=PPT_ACCENT)
        y += 0.55

    boite_titre = slide.shapes.add_textbox(Inches(1), Inches(y), Inches(11.3), Inches(1.3))
    cadre = boite_titre.text_frame
    cadre.word_wrap = True
    p = cadre.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = titre
    formater(run, 38, gras=True, couleur=PPT_BLANC)
    y += 1.3

    ajouter_rectangle(slide, Inches(6.17), Inches(y), Inches(1.0), Pt(2.5), PPT_ACCENT)
    y += 0.35

    if sous_titre:
        boite2 = slide.shapes.add_textbox(Inches(1.5), Inches(y), Inches(10.3), Inches(1.4))
        cadre2 = boite2.text_frame
        cadre2.word_wrap = True
        p = cadre2.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = sous_titre
        formater(run, 19, gras=False, couleur=PPT_BLANC)

    if pied_texte:
        boite3 = slide.shapes.add_textbox(Inches(1.5), Inches(6.5), Inches(10.3), Inches(0.5))
        p = boite3.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = pied_texte
        formater(run, 13, gras=False, couleur=(0xC9, 0xD4, 0xDE))


def construire_pptx():
    diapos = lire_diapositives()
    total = len(diapos)
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    layout_vide = prs.slide_layouts[6]
    largeur = prs.slide_width
    hauteur = prs.slide_height

    for index, diapo in enumerate(diapos):
        slide = prs.slides.add_slide(layout_vide)
        puces = diapo["puces"]

        if index == 0:
            tagline = puces[0] if len(puces) > 0 else ""
            kicker = puces[1] if len(puces) > 1 else "Projet Data Warehouse"
            noms_texte = puces[2] if len(puces) > 2 else ""
            ajouter_diapo_pleine_couleur(slide, largeur, hauteur, diapo["titre"], kicker, tagline, noms_texte)

        elif index == total - 1:
            ajouter_diapo_pleine_couleur(slide, largeur, hauteur, diapo["titre"], "", "", None)
            # Les puces en lignes blanches centrees, sur fond en couleur pleine
            y = 4.55
            for puce in puces:
                boite = slide.shapes.add_textbox(Inches(1.5), Inches(y), Inches(10.3), Inches(0.5))
                p = boite.text_frame.paragraphs[0]
                p.alignment = PP_ALIGN.CENTER
                run = p.add_run()
                run.text = puce
                formater(run, 17, gras=False, couleur=PPT_BLANC)
                y += 0.48
            boite_merci = slide.shapes.add_textbox(Inches(1.5), Inches(y + 0.25), Inches(10.3), Inches(0.5))
            p = boite_merci.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            run = p.add_run()
            run.text = "Merci de votre attention"
            formater(run, 20, gras=True, couleur=PPT_ACCENT)

        else:
            ajouter_entete(slide, largeur, KICKERS.get(index, ""), diapo["titre"])

            a_image = bool(diapo["image"])
            y0, y1 = 1.75, 6.85
            if index in DIAPOS_GRILLE:
                ajouter_grille_cartes(slide, puces, 0.65, y0, 12.68, y1)
            elif a_image:
                ajouter_liste(slide, puces, 0.7, y0, y1, 5.7, taille=19)
                ajouter_image_cadree(slide, BASE_DIR / diapo["image"], 6.75, y0, 12.68, y1)
            else:
                ajouter_liste(slide, puces, 0.9, y0, y1, 11.3, taille=21)

            ajouter_pied_de_page_pptx(slide, index + 1, total)

        if diapo["notes"]:
            slide.notes_slide.notes_text_frame.text = diapo["notes"]

    prs.core_properties.title = "Expose - Buvart Distribution"
    prs.core_properties.author = "Groupe Buvart Distribution"
    prs.save(str(FICHIER_PPTX))
    print("PowerPoint cree :", FICHIER_PPTX, "(%d diapositives)" % len(diapos))


def main():
    construire_docx()
    construire_pptx()


if __name__ == "__main__":
    main()
