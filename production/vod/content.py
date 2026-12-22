"""장 선택기. 환경변수 EP(회차, 기본 1)와 CH(장, 기본 1)로 원고를 고릅니다. EP=1은 content_chN.py, EP=2부터는 content_v02_chN.py입니다. 빌드 스크립트는 모두 이 모듈을 읽습니다."""
import importlib
import os
from pathlib import Path

CH = int(os.environ.get('CH', '1'))
EP = int(os.environ.get('EP', '1'))
MOD = f'content_ch{CH}' if EP == 1 else f'content_v{EP:02}_ch{CH}'
_m = importlib.import_module(MOD)
COURSE, EPISODE, TITLE, SPOKEN, slides = _m.COURSE, _m.EPISODE, _m.TITLE, _m.SPOKEN, _m.slides
TOPIC = _m.TOPIC
HERE = Path(__file__).resolve().parent
BUILD = HERE / (f'build_v{EP:02}_ch{CH}' if EP > 1 else 'build' if CH == 1 else f'build_ch{CH}')     # 장별 중간 산출물
LIPS = BUILD / ('avatar2/lips50.npy' if EP == CH == 1 else 'lips50.npy')
NAME, SLUG = f'V{EP:02}-ch{CH}', f'v{EP:02}-{CH}'
