# KSDD2 yuza nuqsonlarini aniqlash

KolektorSDD2 (KSDD2) datasetida mahsulot yuzasida nuqson bor yoki yo'qligini aniqlaydigan model.

- Model: ResNet18 (tayyor model, nuqson aniqlash uchun qayta o'rgatilgan)
- Natija (test to'plami): aniqlik 0.972, recall 0.845, f1 0.869, auc 0.975
- Dataset: https://www.vicos.si/resources/kolektorsdd2/ (hajmi katta, repositoryda yo'q)

## Fayllar
- `model.pth`: o'rgatilgan model
- `predict.py`: modelni yuklash va rasmni tekshirish
