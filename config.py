# config.py = 환경 설정 파일 (경로, DB, API 키 관리)
import os
from dotenv import load_dotenv  # .env 파일 읽기

# .env 파일 로드
load_dotenv()

# 업로드 이미지 저장 폴더
UPLOAD_DIR = "uploads"

# YOLO 모델 경로
MODEL_PATH = "yolo11s-cls.pt"

# RAG 문서 폴더
RAG_DIR = "rag_docs"

# OpenAI API 키 (.env에서 가져옴)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# MySQL DB 연결 설정 (.env에서 가져옴)
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "style_finder"),
}
