# The 5 A.M. Alarm Clock Text-Off

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

A tiny Python program that writes one short funny line to
`/output/entry.txt`: the text an alarm clock would send its owner at
5 A.M., ending with a period.

The entry is validated before writing: it must be a single line,
1–140 characters long, and end with `.`.

## Run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt` and prints it.

To write somewhere else:

```bash
python3 main.py --output /tmp/entry.txt
```

## Requirements

Python 3, standard library only.

## License

MIT — see [LICENSE](LICENSE).
