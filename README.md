# KSDD2 yuza nuqsonlarini aniqlash

KolektorSDD2 (KSDD2) datasetida mahsulot yuzasida nuqson bor yoki yo'qligini aniqlaydigan model va Telegram bot.

## Loyiha haqida
- **Vazifa:** rasm berilganda "nuqson bor" yoki "nuqson yo'q" deb javob berish (ikki sinfli klassifikatsiya).
- **Dataset:** [KolektorSDD2](https://www.vicos.si/resources/kolektorsdd2/). Hajmi katta bo'lgani uchun repositoryda yo'q.
  - O'rgatish to'plami: 2331 rasm (246 tasi nuqsonli)
  - Test to'plami: 1004 rasm (110 tasi nuqsonli)
- **Model:** ResNet18 (ImageNet'da o'rgatilgan tayyor model), oxirgi qatlami 1 ta chiqishga almashtirilgan.
- **O'rgatish:** 8 epoch, rasm o'lchami 448x160, Adam (lr=0.0001), batch 16.
- **Sinflar nomutanosibligi:** nuqsonli rasmlar taxminan 8.5 marta kam, shuning uchun nuqsonli sinfga ko'proq og'irlik berildi (`pos_weight`).
- **Qaror chegarasi:** nuqson ehtimoli 0.5 dan katta bo'lsa, "nuqson bor".

## Natijalar (test to'plamida)
| Ko'rsatkich | Qiymat |
|---|---|
| Aniqlik (accuracy) | 0.972 |
| Recall | 0.845 |
| F1 | 0.869 |
| AUC | 0.975 |

## Fayllar
- `model.pth`: o'rgatilgan model
- `predict.py`: modelni yuklash va rasmni tekshirish
- `bot.py`: Telegram bot
- `README.md`: shu fayl

## Ishga tushirish (Google Colab)
```python
!git clone https://github.com/ulboganazatbaeva72-gif/ksdd-defect-detection.git
%cd ksdd-defect-detection
!pip install -q pyTelegramBotAPI

import os
from getpass import getpass
os.environ["BOT_TOKEN"] = getpass("Bot tokenni kiriting: ")
!python bot.py
```
Bot tokenini Telegramdagi @BotFather orqali olasiz. Token kodga yozilmaydi.

## Botdan foydalanish
Botga mahsulot yuzasining rasmini yuboring. Bot "NUQSON BOR" yoki "Nuqson yo'q" deb javob beradi va nuqson ehtimolini ko'rsatadi.

## Cheklovlar
- Model **faqat KSDD2 turidagi rasmlar** (qora, to'qimali yuza) uchun o'rgatilgan. Boshqa turdagi rasmlarda (masalan, idish yoki odam rasmi) javobiga ishonib bo'lmaydi.
- **Telegram rasmni siqadi.** Testda 30 ta nuqsonsiz rasmdan asl holatida 1 tasi, Telegramdagi kabi siqilganda 5 tasi xato "nuqson bor" deb topildi. Aniqroq natija uchun rasmni **Fayl** sifatida yuboring (siqilmaydi).
- Bot Colabda ishlaydi, shuning uchun faqat Colab katagi ochiq turganda javob beradi.
