import os
from PyPDF2 import PdfFileReader, PdfFileWriter

def pdf_ajratuvchi(pdf_fayl, sahifa_soni):
    pdf = PdfFileReader(pdf_fayl)
    sahifa_soni = int(sahifa_soni)
    qoshimcha_sahifa = []
    for i in range(sahifa_soni):
        pdf_yozuvchi = PdfFileWriter()
        pdf_yozuvchi.addPage(pdf.getPage(i))
        with open(f"sahifa_{i+1}.pdf", "wb") as fayl:
            pdf_yozuvchi.write(fayl)
    for i in range(sahifa_soni, pdf.numPages):
        qoshimcha_sahifa.append(pdf.getPage(i))
    if qoshimcha_sahifa:
        pdf_yozuvchi = PdfFileWriter()
        for sahifa in qoshimcha_sahifa:
            pdf_yozuvchi.addPage(sahifa)
        with open("qoshimcha_sahifalar.pdf", "wb") as fayl:
            pdf_yozuvchi.write(fayl)

def asosiy():
    pdf_fayl = input("PDF fayl nomini kiriting: ")
    sahifa_soni = input("Qancha sahifagacha ajratishni xohlaysiz: ")
    if os.path.exists(pdf_fayl):
        pdf_ajratuvchi(pdf_fayl, sahifa_soni)
    else:
        print("Fayl topilmadi")

asosiy()

def pdf_birlashtiruvchi():
    fayllar = []
    for fayl in os.listdir():
        if fayl.endswith(".pdf"):
            fayllar.append(fayl)
    fayllar.sort()
    pdf_yozuvchi = PdfFileWriter()
    for fayl in fayllar:
        pdf = PdfFileReader(fayl)
        for i in range(pdf.numPages):
            pdf_yozuvchi.addPage(pdf.getPage(i))
    with open("birlashtirilgan.pdf", "wb") as fayl:
        pdf_yozuvchi.write(fayl)

pdf_birlashtiruvchi()

def pdf_ochuvchi():
    fayl_nomi = input("PDF fayl nomini kiriting: ")
    if os.path.exists(fayl_nomi):
        pdf = PdfFileReader(fayl_nomi)
        print(f"Umumiy sahifa soni: {pdf.numPages}")
        for i in range(pdf.numPages):
            print(f"Sahifa {i+1} matni: {pdf.getPage(i).extractText()}")
    else:
        print("Fayl topilmadi")

pdf_ochuvchi()