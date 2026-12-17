# AI DRF + FastAPI Review & Gateway Platform

**Django REST Framework(DRF)** 기반 상품·리뷰·커뮤니티 백엔드와 **FastAPI AI 서빙 서버**를 연동하기 위해 설계한 모듈형 백엔드 프로젝트입니다.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/DRF-A30000)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)

---

## 1. 프로젝트 개요

- 웹 서비스의 핵심 비즈니스 로직(회원·상품·리뷰·상호작용)은 **Django + DRF**로 관리하고, AI 추론 기능은 별도 **AI Gateway 앱**을 통해 **FastAPI**로 분리·연동하는 2-Tier 백엔드 구조를 설계했습니다.

---

## 2. 주요 도메인 및 기능

| 앱(`backend/apps/`) | 역할 | 주요 모델 / 기능 |
| :--- | :--- | :--- |
| **`accounts`** | 사용자 계정 관리 | 회원가입, 인증, 사용자 프로필 관리 |
| **`products`** | 상품 관리 | `Product` (상품명, 설명, 가격, 이미지 등록·조회) |
| **`reviews`** | 상품 리뷰 관리 | 상품별 리뷰 작성·조회·수정·삭제 |
| **`interactions`** | 리뷰 커뮤니티 기능 | `ReviewLike`(중복 방지 `unique_together`), `ReviewBookmark`, `ReviewComment`, `ReviewReport` |
| **`ai_gateway`** | AI 추론 중계 | `SentimentAnalysisAPIView` — 리뷰 텍스트 감정분석 요청 접수 및 AI 서버 연동 |

---

## 3. 시스템 구조

```text
Client (REST API)
  └── Django + DRF (backend/)
        ├── apps/accounts      (인증·회원)
        ├── apps/products      (상품 CRUD)
        ├── apps/reviews       (리뷰 CRUD)
        ├── apps/interactions  (좋아요·북마크·댓글·신고)
        └── apps/ai_gateway ──▶ FastAPI AI Server (ai-server/)
```

---

## 4. 실행 방법

```bash
# 1. 백엔드 디렉토리 이동 및 마이그레이션
cd backend
python manage.py migrate

# 2. 개발 서버 실행
python manage.py runserver
```

---

## 5. 설계 포인트

- **도메인별 앱 분리:** `accounts`, `products`, `reviews`, `interactions`, `ai_gateway`로 역할을 명확히 나누어 확장성을 확보했습니다.
- **데이터 무결성:** `ReviewLike` 모델에 `unique_together = ("user", "review")` 제약을 두어 동일 사용자의 중복 좋아요를 DB 레벨에서 방지했습니다.
- **AI 서빙 분리 구조:** 무거운 AI 추론을 Django 메인 서버에서 분리해 `ai_gateway` → FastAPI 구조로 확장할 수 있도록 설계했습니다.
