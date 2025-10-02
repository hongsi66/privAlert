# -*- coding: utf-8 -*-
import re
from pathlib import Path
from addresses import address_list

# -----------------------------
# 파일 경로
# -----------------------------
input_file = Path("input.txt")
output_file = Path("output.txt")

# -----------------------------
# 1️⃣ 정규표현식 기반 패턴
# -----------------------------
address_patterns = [
    # 두 글자 이상 광역 단위 (특별시, 광역시, 도)
    re.compile(r"[가-힣]{2,}(특별시|광역시|특별자치도|특별자치시|읍)"),
    # 숫자 포함 지번: 38번지, 12-3번지
    re.compile(r"\d{1,4}(-\d{1,4})?번지"),
    # 숫자 포함 도로명: 테헤란로 123, 종로3길 15
    re.compile(r"[가-힣]+(로|길)\s?\d{1,4}(-\d{1,4})?"),
    # 숫자 포함 길: 123길, 123-4길
    re.compile(r"\d+(?:-\d+)?길")
]

# -----------------------------
# 2️⃣ 파일 읽기
# -----------------------------
with input_file.open(encoding="utf-8") as f:
    text = f.read()

masked_text = text

# -----------------------------
# 3️⃣ 정규표현식 치환
# -----------------------------
for pat in address_patterns:
    masked_text = pat.sub("[주소]", masked_text)

# -----------------------------
# 4️⃣ 사전 기반 치환
# -----------------------------
for addr in address_list:
    masked_text = masked_text.replace(addr, "[주소]")

# -----------------------------
# 5️⃣ 결과 저장
# -----------------------------
with output_file.open("w", encoding="utf-8") as f:
    f.write(masked_text)

print(f"주소 마스킹 완료! 결과는 '{output_file}'에 저장되었습니다.")
