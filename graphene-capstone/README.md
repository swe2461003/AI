# LiC₆ хэт дамжуулалт

Мянганбаатар овогтой Анхбаяр · swe2461003

## Python туршилт

Төслийн үндсэн хавтаснаас:

```powershell
python -m pip install -r requirements.txt
python scripts/prepare_lic6.py
python scripts/calculate_tc.py
python -B -m unittest discover -s tests -v
```

CSV, графикууд `results/superconductivity/` дотор хадгалагдана. Obsidian дээр `wiki` хавтсыг vault болгон нээж, `superconductivity/index.md`-ээс эхэлнэ.

## Quantum ESPRESSO

QE-ийн ажиллах хувилбар болон `runs/superconductivity/pseudo/README.md`-д заасан UPF файлуудыг бэлтгэнэ. QE командууд PATH-д байгаа бол:

```powershell
python scripts/run_qe.py
python scripts/plot_lic6.py
```

Windows бинарын замыг `python scripts/run_qe.py --bin-dir "C:\path\to\qe\bin"` гэж өгч болно. Нэг давхаргат Γ-фононы сонголтыг `--gamma`-аар идэвхжүүлнэ. Скрипт SCF-ийн нийлэлтийг шалгаж, алдаа гарвал тухайн шатанд зогсоно. Графикийг QE-ийн гаралт бий болсны дараа үүсгэнэ.

## Үр дүнгийн эх үүсвэр

Python-ийн CSV болон графикууд бодитоор ажиллуулсан тооцоо. Тайлан дахь электрон бүтэц ба фононы тайлбар нь Profeta et al. (2012)-ийн үр дүнд тулгуурласан. Одоогийн Windows орчинд QE ажиллуулаагүй. GitHub руу нийтлээгүй.

[Судалгааны төлөвлөгөө](docs/superconductivity/research-plan.md) · [Эцсийн тайлан](docs/superconductivity/final-report.md)


## График ба Word тайлан

- [Word тайлан](results/superconductivity/LiC6-tailan-swe2461003.docx)
- [Band/DOS лавлагааны зураг](results/superconductivity/LiC6-band-DOS.png), хавсаргасан дэлгэцийн зургаас ойролцоолон сэргээсэн.
- [Python тооцоолол ба өгүүллийн Tc](results/superconductivity/tc-comparison.png)
