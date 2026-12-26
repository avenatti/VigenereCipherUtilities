"""2026.12.26 - v2.0 CLI tests."""
import pytest
from cli import main

def test_console(capsys):
    assert main(['encrypt','--text','ATTACK','--key','LEMON'])==0
    assert capsys.readouterr().out.strip()=='LXFOPV'

def test_file(tmp_path):
    source=tmp_path/'in.txt'; source.write_text('ATTACK',encoding='utf-8')
    target=tmp_path/'out.txt'
    args=['encrypt','--input',str(source),'--key','LEMON','--output',str(target)]
    main(args)
    assert target.read_text()=='LXFOPV'
    with pytest.raises(SystemExit) as exc: main(args)
    assert exc.value.code==2

def test_square(capsys):
    main(['square']); assert len(capsys.readouterr().out.splitlines())==27

def test_import_safe(capsys):
    import importlib, vigenere_demo
    importlib.reload(vigenere_demo)
    assert not capsys.readouterr().out
