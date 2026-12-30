# Лабораторная работа 2.2 — Терминал Windows и Ubuntu Desktop

**Цель.** Сравнить работу с файлами и каталогами в командной строке Windows и терминале Ubuntu Desktop.

## Ход работы

### Windows · работа с файлами

```bat
ver
echo Ethernet>lab.txt
copy lab.txt result.txt
ren result.txt network.txt
type network.txt
dir /b *.txt
```

~~~text
lab.txt
network.txt
~~~

После копирования осталось два файла. Команда `ren` изменила имя копии, а `type` вывела исходную строку Ethernet. Ключ `/b` оставил в списке только имена. Справка по команде вызывается через `/?`, прерывание — Ctrl+C.

### Ubuntu Desktop · пользователь и рабочий каталог

```bash
whoami
pwd
cd /
pwd
cd ~
pwd
```

В Ubuntu команда `whoami` вывела имя пользователя `mihail`. С помощью `pwd` проверил рабочий каталог до и после переходов — `/home/mihail` → `/` → `/home/mihail`.

## Вывод

В Windows переименование копии сохранило содержимое файла. В Ubuntu команда `cd` изменила рабочий каталог, а пользователь остался прежним.

## Исходный код для Windows

[run.cmd](run.cmd)

[К списку работ](../README.md)
