# download_model.py = YOLO 모델 다운로드 실행 파일
# 이 파일을 실행하면 yolo11s-cls.pt 모델이 자동 다운로드됨

from ultralytics import YOLO

# YOLO11s-cls 모델 다운로드 (분류 모델)
model = YOLO("yolo11s-cls.pt")

print("모델 다운로드 완료:", model.model_name)
