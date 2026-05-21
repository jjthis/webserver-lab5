"""
=================================================================
[과제 5] books/models.py
클래스메서드와 함수 리턴타입을 이용한 간단한 책 대여 서비스
=================================================================

📌 작성 안내
- 이 파일은 빈칸을 채워 완성하는 스켈러튼 코드입니다.
- 각 메서드의 ▼ TODO 주석을 따라 코드를 작성하세요.
- TODO 옆 (n점) 은 배점입니다.

📊 [문제 1] 배점: 총 12점
   - 리턴 타입 힌트 4개 × 1점 = 4점
   - 동작 코드 4개 × 2점 = 8점

📌 힌트 — 이미 import 된 것
   - models.Model
   - QuerySet (from django.db.models import QuerySet)

⚠️ 빈칸 표시
   - "_____" 5개 짜리 밑줄 → 매개변수 이름 등 식별자가 들어갈 자리
   - "return None  # ← 이 줄을 교체" → 올바른 return 문으로 교체
   - "# ▼ TODO" 주석 → 그 자리에 코드 작성 또는 시그니처 수정
"""

from django.db import models
from django.db.models import QuerySet


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title} by {self.author}"

    @classmethod
    def get_all_books(cls) -> QuerySet['Book']:
        return cls.objects.all()

    @classmethod
    def get_books_by_author(cls, author_name: str) -> QuerySet['Book']:
        return cls.objects.filter(author__iexact=author_name)

    @classmethod
    def get_books_by_title_keyword(cls, keyword: str) -> QuerySet['Book']:
        return cls.objects.filter(title__icontains=keyword)

    @classmethod
    def get_books_ordered_by_title(cls) -> QuerySet['Book']:
        return cls.objects.all().order_by('title')
