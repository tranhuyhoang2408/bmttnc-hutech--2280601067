"""Generate the Qt Designer forms and their PyQt5 Python modules."""

from pathlib import Path
from xml.etree import ElementTree as ET

from PyQt5 import uic


HERE = Path(__file__).resolve().parent


def widget(parent, kind, name, label=None):
    element = ET.SubElement(parent, "widget", {"class": kind, "name": name})
    if label is not None:
        prop = ET.SubElement(element, "property", {"name": "text"})
        ET.SubElement(prop, "string").text = label
    return element


def item(layout, child):
    wrapper = ET.SubElement(layout, "item")
    wrapper.append(child)


def layout(parent, kind, name):
    return ET.SubElement(parent, "layout", {"class": kind, "name": name})


def make_form(name, title, fields, buttons):
    root = ET.Element("ui", {"version": "4.0"})
    ET.SubElement(root, "class").text = "MainWindow"
    window = widget(root, "QMainWindow", "MainWindow")
    title_prop = ET.SubElement(window, "property", {"name": "windowTitle"})
    ET.SubElement(title_prop, "string").text = title
    size_prop = ET.SubElement(window, "property", {"name": "minimumSize"})
    size = ET.SubElement(size_prop, "size")
    ET.SubElement(size, "width").text = "600"
    ET.SubElement(size, "height").text = "400"

    central = widget(window, "QWidget", "centralwidget")
    outer = layout(central, "QVBoxLayout", "mainLayout")
    heading = widget(ET.Element("holder"), "QLabel", "heading", title.upper())
    align = ET.SubElement(heading, "property", {"name": "alignment"})
    ET.SubElement(align, "set").text = "Qt::AlignCenter"
    font_prop = ET.SubElement(heading, "property", {"name": "font"})
    font = ET.SubElement(font_prop, "font")
    ET.SubElement(font, "pointsize").text = "15"
    ET.SubElement(font, "bold").text = "true"
    item(outer, heading)

    form = layout(ET.Element("holder"), "QFormLayout", "formLayout")
    for label, kind, field_name in fields:
        row = ET.SubElement(form, "item", {"row": str(len(form) // 2), "column": "0"})
        row.append(widget(ET.Element("holder"), "QLabel", "label_" + field_name, label))
        row = ET.SubElement(form, "item", {"row": str((len(form) - 1) // 2), "column": "1"})
        row.append(widget(ET.Element("holder"), kind, field_name))
    item(outer, form)

    actions = layout(ET.Element("holder"), "QHBoxLayout", "buttonLayout")
    for button_name, label in buttons:
        item(actions, widget(ET.Element("holder"), "QPushButton", button_name, label))
    item(outer, actions)
    ET.SubElement(window, "widget", {"class": "QMenuBar", "name": "menubar"})
    ET.SubElement(window, "widget", {"class": "QStatusBar", "name": "statusbar"})
    ET.SubElement(root, "resources")
    ET.SubElement(root, "connections")

    ui_path = HERE / f"{name}.ui"
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(ui_path, encoding="utf-8", xml_declaration=True)
    with (HERE / f"{name}.py").open("w", encoding="utf-8") as output:
        uic.compileUi(str(ui_path), output, from_imports=True)


SPECS = {
    "caesar": (
        "Caesar Cipher",
        [("Plain Text:", "QPlainTextEdit", "txt_plain_text"),
         ("Key:", "QLineEdit", "txt_key"),
         ("CipherText:", "QPlainTextEdit", "txt_cipher_text")],
        [("btn_encrypt", "Encrypt"), ("btn_decrypt", "Decrypt")],
    ),
    "rsa": (
        "RSA Cipher",
        [("Plain Text:", "QPlainTextEdit", "txt_plain_text"),
         ("CipherText:", "QPlainTextEdit", "txt_cipher_text"),
         ("Information:", "QPlainTextEdit", "txt_info"),
         ("Signature:", "QPlainTextEdit", "txt_sign")],
        [("btn_gen_keys", "Generate Keys"), ("btn_encrypt", "Encrypt"),
         ("btn_decrypt", "Decrypt"), ("btn_sign", "Sign"),
         ("btn_verify", "Verify")],
    ),
    "ecc": (
        "ECC Cipher",
        [("Information:", "QPlainTextEdit", "txt_info"),
         ("Signature:", "QPlainTextEdit", "txt_sign")],
        [("btn_gen_keys", "Generate Keys"), ("btn_sign", "Sign"),
         ("btn_verify", "Verify")],
    ),
}


if __name__ == "__main__":
    import sys

    for form_name in sys.argv[1:]:
        make_form(form_name, *SPECS[form_name])
