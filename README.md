# PC Cleaner / Miner Hunter

Programa Python Windows/Linux para buscar procesos sospechosos y mineros por nombre y consumo.

## Uso

```bash
python3 pc_cleaner.py
python3 pc_cleaner.py --json
```

- Sin argumentos: muestra en consola el sistema, los procesos sospechosos y los procesos que más CPU consumen.
- Con `--json`: devuelve esa misma información en JSON, útil para guardar un informe o procesarlo con otra herramienta.

## Qué revisa

- En Windows obtiene los procesos con PowerShell (`Get-Process`) ordenados por CPU.
- En Linux usa `ps aux --sort=-%cpu`.
- Marca como sospechosos los procesos cuyo nombre contiene palabras clave asociadas a minería o herramientas conocidas, como `xmrig`, `minerd`, `nicehash`, `anydesk` o `teamviewer`.
- Muestra los 30 procesos con mayor consumo de CPU para facilitar la revisión manual.

## Seguridad

Solo informa: no mata procesos ni borra archivos sin confirmación del técnico. Que un proceso aparezca como sospechoso no confirma que sea malicioso; hay que verificar su origen antes de actuar.
