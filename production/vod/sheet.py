"""python3 sheet.py <폴더> <출력 접두어> [열 수] : 정지 화면을 모아 한 장씩 확인용 이미지로 만듭니다."""
import sys
from pathlib import Path
from PIL import Image
d, out, cols = Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 5
f = sorted(d.glob('*.png')) or sorted(d.glob('*.jpg'))
W, H = 1920 // cols, 1080 // cols
per = cols * 7
for k in range(0, len(f), per):
    part = f[k:k + per]
    im = Image.new('RGB', (cols * (W + 6), ((len(part) - 1) // cols + 1) * (H + 6)), '#888')
    for n, p in enumerate(part):
        im.paste(Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS), ((n % cols) * (W + 6), (n // cols) * (H + 6)))
    im.save(f'{out}{k // per}.jpg', quality=88)
print(len(f), '장', (len(f) - 1) // per + 1, '시트')
