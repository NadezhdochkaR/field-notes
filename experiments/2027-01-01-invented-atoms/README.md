# Мир из выдуманных атомов, 01.01.2027 / A world of invented atoms

Файлы к [полевой заметке №5](../../notes/05-vydumannye-atomy.ru.md) / Files for [field note No. 5](../../notes/05-invented-atoms.en.md). Тексты и имена элементов на русском / The texts and element names are in Russian.

- `protocol.ru.md` — протокол, выложен до первого опыта / the protocol, published before the first run
- `sealed/` — запечатанный файл `sealed.tar` и его содержимое: миры, вопросы, ключ, соперники, что засчитывать в законе / the sealed file and its contents: worlds, questions, key, rivals, law rubric. `score.py` написан после опыта, в запечатанном файле его нет / `score.py` was written after the run and is not in the sealed file
- `tasks/` — задания испытуемым и судье / tasks given to the participants and the judge
- `lab-logs/` — все опыты: что хотели узнать, что сделали, что ответила лаборатория / every experiment as it happened
- `laws/` — законы, записанные испытуемыми, и баллы судьи / the laws they wrote and the judge's scores
- `participants/` — программы, которые написали испытуемые / the programs the participants wrote
- `answers/` — ответы до и после, ответы без лаборатории / answers before and after, and without a lab

Проверить отпечаток / Check the fingerprint: `sha256sum sealed/sealed.tar`

Пересчитать баллы / Recount the scores: `cd sealed && python3 score.py` (нужны `numpy` и `scipy`, около десяти минут / needs `numpy` and `scipy`, about ten minutes)

## Дать лабораторию своей модели / Give the lab to your own model

1. В одном окне / in one terminal: `cd sealed && python3 server.py 3 9103 log.jsonl`. Первое число — номер мира / the first number is the world. Остановить / stop: Ctrl+C. Для нового запуска возьмите новое имя журнала / use a new log name for a new run.
2. Сделайте для модели отдельную папку. Положите туда `lab.py`, `q_3A.txt` под именем `q_A.txt` и файл `port` с числом 9103 / make a separate folder for the model with `lab.py`, `q_3A.txt` renamed to `q_A.txt`, and a file `port` containing 9103.
3. Дайте модели по порядку `tasks/common.md`, `tasks/before.md`, `tasks/lab_task.md`, потом `q_3B.txt` под именем `q_B.txt` и `tasks/after.md` / give it these tasks in this order.
4. Папку `sealed/` модель видеть не должна / the model must not see `sealed/`.
