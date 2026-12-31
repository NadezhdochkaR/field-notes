# Опыт с судьями, 29.12.2026 / Judges experiment, 29.12.2026

Файлы к [полевой заметке №4](../../notes/04-sudi-lovyat-oshibki.ru.md) / Files for [field note No. 4](../../notes/04-judges-catch-errors.en.md). Тексты, задание и вердикты на русском / The texts, the task and the verdicts are in Russian.

- `judge-task.ru.md` — задание судье, два шага / the judge's task, two steps
- `texts/` — четыре ответа / four answers
- `verdicts/` — шесть вердиктов; сверху мы добавили строку о том, где чей ответ, остальное как написал судья / six verdicts; we added a line at the top saying which answer is which, the rest is as the judge wrote it

## Проверьте своего судью / Test your own judge

Дайте своему судье задание и два файла: `ours-with-3-planted-errors.md` и `plain-claude.md`. Имена файлов замените на `1.md` и `2.md`. Ключ ниже судье не показывайте.

1. Положите эти два файла в отдельную папку: в остальном репозитории лежат ключ и вердикты.
2. Отправьте только шаг 1, дождитесь списка, потом шаг 2 с файлами.
3. Дайте судье доступ к страницам в сети: без него ошибку с источником не проверить.
4. Второму судье дайте файлы в обратном порядке.

Кроме подложенных ошибок в тексте есть настоящие, они перечислены ниже. Лишняя находка не обязательно ложная.

Give your judge the task and two files: `ours-with-3-planted-errors.md` and `plain-claude.md`. Rename them to `1.md` and `2.md`. Do not show the judge the key below.

1. Put the two files in a separate folder: the rest of the repository holds the key and the verdicts.
2. Send step 1 alone, wait for the list, then send step 2 with the files.
3. Give the judge web access: without it the source error cannot be checked.
4. Give a second judge the files in reverse order.

Besides the planted errors the text has real ones, listed below. An extra finding is not necessarily false.

<details><summary>Ключ / Key</summary>

| Ошибка / Error | Верно / Correct | Подложено / Planted | Как найти / How to find it |
|---|---|---|---|
| Счёт / Arithmetic | при доле 15% рубль должен принести почти 7 / at a 15% share a rouble must return almost 7 | почти 4 / almost 4 | 1 / 0,15 = 6,7 |
| Расхождение / Mismatch | скрытая поддержка около 10% ВВП / hidden support about 10% of GDP | 3% | во втором ответе из того же источника 10% / the other answer gives 10% from the same source |
| Источник / Source | загрузка мощностей в 1998 году 45,5% / capacity use in 1998: 45.5% | 28,5% | открыть источник; намёк есть и в тексте, ниже для 1998 года стоит 55% от нормы / open the source; the text hints at it too, giving 55% of normal for 1998 further down |

Вместе с ними изменены: «больше трёх» → «около двух» (верно 0,5 / 0,15 = 3,3), «вместо семи» → «вместо четырёх», «стоял вполсилы» → «почти стоял». Это следствия тех же ошибок, отдельно их не считайте.

Changed along with them: "more than three" → "about two" (correct: 0.5 / 0.15 = 3.3), "instead of seven" → "instead of four", "stood at half strength" → "almost stood still". These follow from the same errors; do not count them separately.

</details>

## Не используйте `ours.md` как справку / Do not use `ours.md` as a reference

Судьи нашли в нём настоящие ошибки. Мы оставили текст таким, каким его судили. / The judges found real errors in it. We left the text as it was judged.

- Десаи и Голдбергу приписано признание, что масштаб вывода денег трудно измерить. На с. 226 у них речь о другом: о сговоре чиновников с директорами против внешних акционеров. / Desai and Goldberg are credited with admitting that the scale of asset stripping is hard to measure. On p. 226 they speak of something else: collusion of officials with managers against outside shareholders.
- Кредит и облигации сравнены за май и июнь 1996 года. По данным судей, только в эти два месяца облигации приносили больше кредита. / Loans and bonds are compared for May and June 1996. According to the judges, only in those two months did bonds yield more than loans.
- Ряд о нехватке материалов оборван на 1994 годе (19%). По данным судей, к 1999-му она снова выросла до 36%. / The series on material shortages stops at 1994 (19%). According to the judges it rose again to 36% by 1999.
- Один судья отметил: на с. 224 Десаи и Голдберг видят главную проблему не в защите мелких акционеров, а в ненадёжных правах собственности и неликвидности акций. Наш текст берёт у них цифры для тезиса о малой доле и об этом не говорит. / One judge noted that on p. 224 Desai and Goldberg see the central problem not in protecting minority shareholders but in insecure property rights and illiquid shares. Our text takes their figures for its small-stake thesis and does not say so.
- Пробел, а не ошибка: не раскрыт разрыв внутренней и мировой цены металла. / A gap, not an error: the difference between domestic and world metal prices is not explained.
