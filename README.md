# AI DRF + FastAPI Review & Gateway Scaffolding

**Django REST Framework(DRF)** 기반 상품·리뷰·커뮤니티 도메인 백엔드와 향후 **FastAPI AI 추론 서버** 분리를 염두에 두고 구성한 **AI Gateway 인터페이스 스캐폴딩(실습) 프로젝트**입니다.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/DRF-A30000)

---

## 1. 프로젝트 개요 및 현재 구현 범위

- 웹 서비스의 핵심 비즈니스 로직(회원·상품·리뷰·상호작용)을 **Django + DRF** 도메인 앱으로 분리 설계하고, AI 추론 연동을 위한 **`ai_gateway` 인터페이스 계층**을 연습한 저장소입니다.
- **구현 상태 안내:**
  - `backend/apps/` (`accounts`, `products`, `reviews`, `interactions`): 모델·시리얼라이저·API 뷰 구현
  - `backend/apps/ai_gateway/views.py` (`SentimentAnalysisAPIView`): FastAPI 연동 전 단계의 요청 접수 인터페이스 스텁(입력 텍스트를 받아 고정 형식 JSON 반환)
  - `ai-server/`: 향후 FastAPI 추론 서버를 독립 배치하기 위한 예약 디렉터리(`.gitkeep`)
  - *(실제 Django/DRF · FastAPI · Celery · Redis · PostgreSQL 비동기 연동 구현은 [vision_action_platform](https://github.com/sonsw4010-cmyk/vision_action_platform) 및 [fastapi_resnet18](https://github.com/sonsw4010-cmyk/fastapi_resnet18) 저장소에서 확인할 수 있습니다.)*

---

## 2. 주요 도메인 및 기능

| 앱(`backend/apps/`) | 역할 | 주요 모델 / 기능 |
| :--- | :--- | :--- |
| **`accounts`** | 사용자 계정 관리 | 커스텀 `User` 모델, 회원가입·인증·프로필 관리 |
| **`products`** | 상품 관리 | `Product` (상품명, 설명, 가격, 이미지 등록·조회) |
| **`reviews`** | 상품 리뷰 관리 | 상품별 리뷰 작성·조회·수정·삭제 |
| **`interactions`** | 리뷰 커뮤니티 기능 | `ReviewLike`(중복 방지 `unique_together`), `ReviewBookmark`, `ReviewComment`, `ReviewReport` |
| **`ai_gateway`** | AI 추론 게이트웨이 스텁 | `SentimentAnalysisAPIView` — 리뷰 텍스트 감정분석 요청 접수 인터페이스(스캐폴딩) |

---

## 3. 디렉터리 구조

```text
ai_drf_fast-api/
├── .env.example          (환경변수 템플릿: DJANGO_SECRET_KEY, DEBUG, ALLOWED_HOSTS)
├── requirements.txt      (backend/requirements.txt 참조)
├── ai-server/            (FastAPI 서버 분리 배치용 예약 디렉터리)
└── backend/              (Django + DRF 백엔드)
    ├── requirements.txt
    ├── manage.py
    ├── mysite/           (설정 및 루트 URL)
    └── apps/
        ├── accounts      (인증·회원)
        ├── products      (상품 CRUD)
        ├── reviews       (리뷰 CRUD)
        ├── interactions  (좋아요·북마크·댓글·신고)
        └── ai_gateway    (AI 연동 인터페이스 스텁)
```

---

## 4. 실행 방법

```bash
# 1. 환경변수 설정
cp .env.example .env

# 2. 가상환경 생성 및 의존성 설치
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 3. 백엔드 마이그레이션 및 개발 서버 실행
cd backend
python manage.py migrate
python manage.py runserver
```

---

## 5. 설계 포인트

- **도메인별 앱 분리:** `accounts`, `products`, `reviews`, `interactions`, `ai_gateway`로 역할을 나누어 확장 가능한 모듈형 구조를 연습했습니다.
- **데이터 무결성:** `ReviewLike` 모델에 `unique_together = ("user", "review")` 제약을 두어 동일 사용자의 중복 좋아요를 DB 레벨에서 방지했습니다.
- **설정 분리:** `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`를 환경변수(`.env`)로 분리해 소스코드에 민감 정보가 남지 않도록 구성했습니다.
