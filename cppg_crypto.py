# -*- coding: utf-8 -*-
"""
CPPG(개인정보관리사) 학습 데이터 잠금 유틸.

- CPPG 문항·요약 원본은 저장소에 올리지 않는다(로컬 `cppg_local/` 전용, .gitignore).
- 빌드할 때 PBKDF2-SHA256(기본 600,000회) → AES-256-GCM 으로 암호화해
  `cppg_questions.enc.js` (window.CPPG_ENC = {...}) 만 공개 저장소에 남긴다.
- Study 페이지는 브라우저 WebCrypto(crypto.subtle)로 같은 값에서 열쇠를 유도해 복호화한다.
- 비밀번호는 `.env` 의 `CPPG_ACCESS_PASSWORD` 또는 환경변수에서만 읽고,
  로그·HTML·JS·git 어디에도 기록하지 않는다.

공개 저장소(=GitHub Actions 체크아웃)에는 원본도 비밀번호도 없으므로
`ensure_enc_file()` 은 이미 커밋된 암호문을 그대로 유지한다.
"""
import base64
import hashlib
import json
import os
import secrets

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(BASE_DIR, ".env")
LOCAL_DIR = os.path.join(BASE_DIR, "cppg_local")
QUESTIONS_PATH = os.path.join(LOCAL_DIR, "cppg_questions.json")
SUMMARIES_PATH = os.path.join(LOCAL_DIR, "cppg_summaries.json")
ENC_PATH = os.path.join(BASE_DIR, "cppg_questions.enc.js")

PBKDF2_ITERATIONS = 600000
KEY_ID = "cppg-2026"
AAD = b"infosec-archive/cppg/v1"


def get_password():
    """로컬 .env 또는 환경변수에서만 CPPG 열람 비밀번호를 읽는다."""
    value = os.environ.get("CPPG_ACCESS_PASSWORD")
    if value:
        return value.strip()
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("CPPG_ACCESS_PASSWORD="):
                    return line.split("=", 1)[1].strip()
    return None


def load_local_payload():
    """로컬 CPPG 원본(문항 + 요약)을 읽는다. 없으면 None."""
    if not (os.path.exists(QUESTIONS_PATH) and os.path.exists(SUMMARIES_PATH)):
        return None
    with open(QUESTIONS_PATH, "r", encoding="utf-8") as f:
        questions = json.load(f)
    with open(SUMMARIES_PATH, "r", encoding="utf-8") as f:
        summaries = json.load(f)
    return {"questions": questions, "summaries": summaries}


def payload_fingerprint(payload):
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def _b64(raw):
    return base64.b64encode(raw).decode("ascii")


def encrypt_payload(payload, password, iterations=PBKDF2_ITERATIONS):
    """PBKDF2-SHA256 + AES-256-GCM 으로 암호화한 봉투(dict)를 만든다."""
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM

    if not password:
        raise ValueError("CPPG_ACCESS_PASSWORD 가 없습니다.")
    plaintext = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    salt = secrets.token_bytes(16)
    iv = secrets.token_bytes(12)
    key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations, dklen=32)
    ciphertext = AESGCM(key).encrypt(iv, plaintext, AAD)
    return {
        "v": 1,
        "kid": KEY_ID,
        "kdf": "PBKDF2-SHA256",
        "iter": iterations,
        "salt": _b64(salt),
        "iv": _b64(iv),
        "ct": _b64(ciphertext),
        "src": payload_fingerprint(payload),
        "counts": {
            "questions": len(payload.get("questions") or []),
            "summaries": len(((payload.get("summaries") or {}).get("summaries")) or []),
        },
    }


def decrypt_envelope(envelope, password):
    """테스트·검증용 복호화. 브라우저와 같은 방식(PBKDF2 → AES-256-GCM)으로 연다."""
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM

    salt = base64.b64decode(envelope["salt"])
    iv = base64.b64decode(envelope["iv"])
    ct = base64.b64decode(envelope["ct"])
    key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt,
                              int(envelope["iter"]), dklen=32)
    plaintext = AESGCM(key).decrypt(iv, ct, AAD)
    return json.loads(plaintext.decode("utf-8"))


def read_enc_file(path=ENC_PATH):
    """커밋된 `cppg_questions.enc.js` 를 dict 로 읽는다. 없거나 형식이 다르면 None."""
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read().strip()
    marker = "window.CPPG_ENC = "
    if not raw.startswith(marker):
        return None
    body = raw[len(marker):].rstrip()
    if body.endswith(";"):
        body = body[:-1]
    try:
        return json.loads(body)
    except ValueError:
        return None


def render_enc_js(envelope):
    body = json.dumps(envelope, ensure_ascii=False, separators=(",", ":"))
    return "window.CPPG_ENC = " + body + ";\n"


def ensure_enc_file(force=False, logger=print):
    """
    로컬 원본 + 비밀번호가 있으면 암호문을 (재)생성하고,
    원본이 그대로면 파일을 건드리지 않는다(매일 빌드 커밋 노이즈 방지).

    반환: {"written": bool, "reason": str, "counts": {...} | None}
    """
    existing = read_enc_file()
    payload = load_local_payload()
    if payload is None:
        if existing:
            logger("-> CPPG 암호문 유지 (로컬 원본 없음 · 공개 체크아웃)")
            return {"written": False, "reason": "no-local-source",
                    "counts": existing.get("counts")}
        raise SystemExit("[실패] CPPG 원본(cppg_local/)도 암호문(cppg_questions.enc.js)도 없습니다.")

    password = get_password()
    if not password:
        logger("-> CPPG 암호문 유지 (CPPG_ACCESS_PASSWORD 미설정 · .env 확인)")
        return {"written": False, "reason": "no-password", "counts": existing.get("counts") if existing else None}

    fingerprint = payload_fingerprint(payload)
    if not force and existing and existing.get("src") == fingerprint \
            and int(existing.get("iter") or 0) == PBKDF2_ITERATIONS:
        logger("-> CPPG 암호문 최신 (원본 변경 없음)")
        return {"written": False, "reason": "up-to-date", "counts": existing.get("counts")}

    envelope = encrypt_payload(payload, password)
    tmp = ENC_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(render_enc_js(envelope))
    os.replace(tmp, ENC_PATH)
    logger("-> CPPG 암호문 생성 완료 (문항 %d · 요약 %d · PBKDF2 %d회)"
           % (envelope["counts"]["questions"], envelope["counts"]["summaries"], envelope["iter"]))
    return {"written": True, "reason": "rebuilt", "counts": envelope["counts"]}


def generate_password(groups=4, size=4):
    """입력하기 쉬운 비밀번호(모호한 0/O/1/l/I 제외). 예: Kx7R-m3pQ-t9wZ-b4nH"""
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789"
    chunks = []
    for _ in range(groups):
        chunks.append("".join(secrets.choice(alphabet) for _ in range(size)))
    return "-".join(chunks)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "new-password":
        print(generate_password())
    else:
        result = ensure_enc_file(force="--force" in sys.argv)
        print(json.dumps(result, ensure_ascii=False))
