"""2026.12.26 - v2.0: command-line interface with UTF-8 file support."""
import argparse
from pathlib import Path
from vigenere import __version__, compute_vigenere, Method
from cryptanalysis import estimate_key, period_scores, kasiski
from freqAnalysis import getLetterCount
from string import ascii_uppercase


def main(argv=None):
    parser = argparse.ArgumentParser(description='Educational Vigenere toolkit (not modern security)')
    parser.add_argument('--version', action='version', version=__version__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('encrypt','decrypt','crack','analyze','frequency','square'):
        p = sub.add_parser(name)
        if name != 'square':
            source = p.add_mutually_exclusive_group(required=True)
            source.add_argument('--text')
            source.add_argument('--input',type=Path)
        p.add_argument('--output',type=Path)
        if name in ('encrypt','decrypt','crack','analyze'):
            p.add_argument('--legacy',action='store_true')
        if name in ('encrypt','decrypt'):
            p.add_argument('--key',required=True)
            p.add_argument('--preserve-case',action='store_true')
        if name == 'crack':
            p.add_argument('--period',type=int,required=True)
        if name == 'analyze':
            p.add_argument('--maximum',type=int,default=20)
    a = parser.parse_args(argv)
    try:
        if a.command == 'square':
            result = '  '+ ' '.join(ascii_uppercase)+'\n'+'\n'.join(c+' '+' '.join(ascii_uppercase[i:]+ascii_uppercase[:i]) for i,c in enumerate(ascii_uppercase))
        else:
            text = a.text if a.text is not None else a.input.read_text(encoding='utf-8')
            if a.command in ('encrypt','decrypt'):
                result = compute_vigenere(text,a.key,Method[a.command.upper()],legacy=a.legacy,preserve_case=a.preserve_case)
            elif a.command == 'crack':
                key = estimate_key(text,a.period,legacy=a.legacy)
                result = f'Estimated key: {key}\nPlaintext estimate: {compute_vigenere(text,key,Method.DECRYPT,legacy=a.legacy)}'
            elif a.command == 'analyze':
                result = 'Mean column IC:\n'+'\n'.join(f'{p}: {s:.4f}' for p,s in period_scores(text,a.maximum,legacy=a.legacy))
                if not a.legacy:
                    result += '\nKasiski factor counts: '+str(kasiski(text,maximum=max(2,a.maximum)))
            else:
                counts = getLetterCount(text)
                peak = max(counts.values()) or 1
                result = '\n'.join(f'{c} {n:6} '+ '#' * round(40*n/peak) for c,n in counts.items())
        if a.output:
            with a.output.open('x',encoding='utf-8') as f:
                f.write(result)
        else:
            print(result)
    except (ValueError,OSError) as exc:
        parser.exit(2,f'Error: {exc}\n')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
