#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_study_html.py:
보안 채용공고 메인 웹사이트(index.html)와 100% 동일한 디자인 시스템,
컬러 팔레트, 폰트 자간, 헤더/내비게이션, 카드 섀도우를 공유하는
'시험 공부' 통합 허브 HTML 생성 스크립트
"""

import json
import os

from html_guard import harden_html
import monetization
import ui_shell

base_dir = os.path.dirname(os.path.abspath(__file__))
# 미리보기 빌드(테스트)에서만 다른 경로로 쓸 수 있게 열어 둔다.
out_path = os.environ.get('STUDY_OUT_HTML') or os.path.join(base_dir, 'study.html')

# CPPG 문항·요약은 평문 JS(cppg_questions.js)로 내보내지 않는다.
# 로컬 원본(cppg_local/) + .env 의 CPPG_ACCESS_PASSWORD 가 있으면 AES-256-GCM 암호문만
# 갱신하고, 없으면(공개 체크아웃·GitHub Actions) 커밋된 암호문을 그대로 둔다.
from cppg_crypto import ensure_enc_file
ensure_enc_file()

html_content = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>시험 공부 &amp; 맞춤 AI 스터디 허브 | Infosec Archive</title>
  <meta name="description" content="CPPG 실전 모의고사 5회 400제와 AI 개인정보보호 특강 30제(총 430제), 문제 섞기·한 문제씩 풀기, 정보보안기사(필기·실기), ISMS-P 인증심사원 기출 퀴즈와 전 과목 핵심 요약노트 및 파일/URL 맞춤 분석 학습 허브입니다.">
  <link rel="icon" type="image/png" href="logo.png">
  <link rel="apple-touch-icon" href="logo.png">
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css" integrity="sha384-SN6A48CJQjx946+DRb8wsoifC4a8ur9ZS6R+HCTgnBHOKCa6GLXAR3Qn8d1jztxg" crossorigin="anonymous" />
  <style>
    :root {
      --font-sans: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif;
      
      --bg-page: #f8fafc;
      --bg-surface: #ffffff;
      --bg-subtle: #f1f5f9;
      --bg-muted: #e2e8f0;
      
      --border-subtle: #f1f5f9;
      --border-default: #e2e8f0;
      --border-strong: #cbd5e1;
      
      --text-primary: #0f172a;
      --text-secondary: #475569;
      --text-muted: #94a3b8;
      
      --accent-primary: #2563eb;
      --accent-hover: #1d4ed8;
      --accent-subtle: #eff6ff;
      
      --success-bg: #ecfdf5;
      --success-text: #059669;
      --success-border: #a7f3d0;
      
      --urgent-bg: #fef2f2;
      --urgent-text: #dc2626;
      --urgent-border: #fecaca;
      
      --warning-bg: #fff7ed;
      --warning-text: #ea580c;
      --warning-border: #fed7aa;
      
      --card-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.04), 0 1px 2px -1px rgba(0, 0, 0, 0.02);
      --card-shadow-hover: 0 10px 25px -5px rgba(0, 0, 0, 0.06), 0 8px 10px -6px rgba(0, 0, 0, 0.04);
    }

    [data-theme="dark"] {
      --bg-page: #09090b;
      --bg-surface: #18181b;
      --bg-subtle: #27272a;
      --bg-muted: #3f3f46;
      
      --border-subtle: #1f1f23;
      --border-default: #27272a;
      --border-strong: #3f3f46;
      
      --text-primary: #f4f4f5;
      --text-secondary: #a1a1aa;
      --text-muted: #71717a;
      
      --accent-primary: #3b82f6;
      --accent-hover: #60a5fa;
      --accent-subtle: rgba(59, 130, 246, 0.15);
      
      --success-bg: rgba(16, 185, 129, 0.15);
      --success-text: #34d399;
      --success-border: rgba(16, 185, 129, 0.3);
      
      --urgent-bg: rgba(239, 68, 68, 0.15);
      --urgent-text: #f87171;
      --urgent-border: rgba(239, 68, 68, 0.3);
      
      --warning-bg: rgba(234, 88, 12, 0.15);
      --warning-text: #fb923c;
      --warning-border: rgba(234, 88, 12, 0.3);
      
      --card-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.3);
      --card-shadow-hover: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: var(--font-sans);
      background-color: var(--bg-page);
      color: var(--text-primary);
      line-height: 1.5;
      letter-spacing: -0.02em;
      min-height: 100vh;
      -webkit-font-smoothing: antialiased;
      transition: background-color 0.2s ease, color 0.2s ease;
    }

    /* Global Header (index.html과 100% 동일) */
    .navbar {
      position: sticky;
      top: 0;
      z-index: 50;
      background: var(--bg-surface);
      border-bottom: 1px solid var(--border-default);
      transition: background-color 0.2s ease, border-color 0.2s ease;
    }

    .nav-container {
      max-width: 1360px;
      margin: 0 auto;
      padding: 0 20px;
      height: 60px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .nav-brand {
      display: flex;
      align-items: center;
      gap: 10px;
      text-decoration: none;
      color: inherit;
    }

    .brand-logo-img {
      width: 28px;
      height: 28px;
      border-radius: 7px;
      object-fit: cover;
      display: block;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.15);
      flex-shrink: 0;
    }

    .brand-name {
      font-size: 17px;
      font-weight: 700;
      letter-spacing: -0.03em;
      color: var(--text-primary);
    }

    .nav-tabs {
      display: flex;
      gap: 5px;
      margin-left: 10px;
      flex: 1 1 auto;
      min-width: 0;
      overflow-x: auto;
      white-space: nowrap;
      scrollbar-width: none;
      -ms-overflow-style: none;
    }

    .nav-tabs::-webkit-scrollbar { display: none; }

    .nav-tab-item {
      padding: 5px 10px;
      border-radius: 18px;
      font-size: 12px;
      font-weight: 600;
      text-decoration: none;
      color: var(--text-secondary);
      transition: all 0.15s ease;
      white-space: nowrap;
    }

    .nav-tab-item:hover {
      background: var(--bg-subtle);
      color: var(--text-primary);
    }

    .nav-tab-item.active {
      background: var(--accent-primary);
      color: #ffffff !important;
    }

    .nav-actions {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .update-meta {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 12px;
      color: var(--text-muted);
    }

    .live-dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: #10b981;
      display: inline-block;
    }

    .icon-btn {
      width: 34px;
      height: 34px;
      border-radius: 8px;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-secondary);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.15s ease;
    }

    .icon-btn:hover {
      background: var(--bg-subtle);
      color: var(--text-primary);
    }

    /* Main Container */
    .main-wrap {
      max-width: 1140px;
      margin: 0 auto;
      padding: 28px 20px 80px;
    }

    /* Hero Section */
    .hero {
      margin-bottom: 24px;
      text-align: center;
    }

    .hero-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 12px;
      background: var(--accent-subtle);
      color: var(--accent-primary);
      font-size: 12px;
      font-weight: 600;
      border-radius: 20px;
      margin-bottom: 10px;
      border: 1px solid rgba(37, 99, 235, 0.2);
    }

    .hero-title {
      font-size: 26px;
      font-weight: 800;
      letter-spacing: -0.03em;
      margin-bottom: 6px;
      color: var(--text-primary);
    }

    .hero-desc {
      font-size: 14px;
      color: var(--text-secondary);
      line-height: 1.5;
    }

    /* Category Bar Section */
    .category-section {
      margin-bottom: 20px;
    }

    .category-label {
      font-size: 11.5px;
      font-weight: 700;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .category-bar {
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding-bottom: 4px;
      scrollbar-width: none;
      -webkit-overflow-scrolling: touch;
    }
    .category-bar::-webkit-scrollbar { display: none; }

    .cat-chip {
      padding: 7px 14px;
      border-radius: 20px;
      font-size: 13px;
      font-weight: 600;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-secondary);
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s ease;
      box-shadow: var(--card-shadow);
    }

    .cat-chip:hover {
      border-color: var(--border-strong);
      color: var(--text-primary);
    }

    .cat-chip.active {
      background: var(--text-primary);
      color: var(--bg-surface) !important;
      border-color: var(--text-primary);
    }

    .cat-chip.add-chip {
      background: var(--bg-subtle);
      border-style: dashed;
      color: var(--accent-primary);
    }
    .cat-chip.add-chip:hover {
      border-color: var(--accent-primary);
      background: var(--accent-subtle);
    }

    /* Add Resource Panel */
    .add-resource-panel {
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 12px;
      padding: 20px;
      margin-bottom: 24px;
      box-shadow: var(--card-shadow);
      display: none;
    }
    .add-resource-panel.show { display: block; }

    .panel-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 16px;
      padding-bottom: 12px;
      border-bottom: 1px solid var(--border-default);
    }

    .panel-title {
      font-size: 15px;
      font-weight: 700;
      color: var(--text-primary);
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .panel-close {
      background: none;
      border: none;
      font-size: 18px;
      color: var(--text-muted);
      cursor: pointer;
      padding: 4px;
    }
    .panel-close:hover { color: var(--text-primary); }

    .form-group { margin-bottom: 16px; }
    .form-label { display: block; font-size: 12px; font-weight: 600; color: var(--text-secondary); margin-bottom: 6px; }
    .form-input {
      width: 100%;
      padding: 9px 12px;
      border-radius: 8px;
      border: 1px solid var(--border-default);
      background: var(--bg-page);
      color: var(--text-primary);
      font-size: 13.5px;
      outline: none;
      transition: border-color 0.15s ease;
    }
    .form-input:focus { border-color: var(--accent-primary); }

    .source-type-selector { display: flex; gap: 8px; margin-bottom: 12px; }
    .source-type-btn {
      flex: 1;
      padding: 8px;
      border-radius: 8px;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-secondary);
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
    }
    .source-type-btn.active {
      border-color: var(--accent-primary);
      background: var(--accent-subtle);
      color: var(--accent-primary);
    }

    .drop-zone {
      border: 2px dashed var(--border-strong);
      border-radius: 10px;
      padding: 24px;
      text-align: center;
      cursor: pointer;
      background: var(--bg-page);
      transition: all 0.15s;
    }
    .drop-zone:hover { border-color: var(--accent-primary); background: var(--accent-subtle); }
    .drop-icon { font-size: 28px; margin-bottom: 8px; color: var(--text-muted); }
    .drop-text { font-size: 13px; font-weight: 600; color: var(--text-primary); }
    .drop-hint { font-size: 11.5px; color: var(--text-muted); margin-top: 4px; }

    .panel-options { display: flex; flex-direction: column; gap: 8px; }
    .option-check { display: flex; align-items: center; gap: 8px; font-size: 12.5px; color: var(--text-secondary); cursor: pointer; }
    .option-check input { accent-color: var(--accent-primary); }

    .submit-btn {
      width: 100%;
      padding: 10px;
      border-radius: 8px;
      background: var(--accent-primary);
      color: #ffffff;
      border: none;
      font-size: 13.5px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: background 0.15s;
    }
    .submit-btn:hover { background: var(--accent-hover); }

    /* Top Stats Grid */
    .stats-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
      margin-bottom: 20px;
    }

    .stat-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 12px;
      padding: 14px 16px;
      box-shadow: var(--card-shadow);
      transition: all 0.15s ease;
    }

    .stat-label {
      font-size: 11.5px;
      font-weight: 600;
      color: var(--text-muted);
      margin-bottom: 4px;
    }

    .stat-val {
      font-size: 20px;
      font-weight: 800;
      letter-spacing: -0.02em;
      color: var(--text-primary);
    }
    .stat-val.accent { color: var(--accent-primary); }

    /* Mode Segmented Control Bar */
    .mode-nav-grid {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 8px;
      margin-bottom: 16px;
      background: var(--bg-subtle);
      padding: 4px;
      border-radius: 12px;
      border: 1px solid var(--border-default);
    }

    .mode-btn {
      padding: 8px 12px;
      border-radius: 8px;
      font-size: 13px;
      font-weight: 600;
      border: none;
      background: transparent;
      color: var(--text-secondary);
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      min-width: 0;
      transition: background-color 0.15s ease, color 0.15s ease;
      white-space: nowrap;
    }

    .mode-btn:hover { color: var(--text-primary); }

    .mode-btn.active {
      background: var(--bg-surface);
      color: var(--text-primary);
      box-shadow: var(--card-shadow);
    }

    /* Controls Bar */
    .controls-bar {
      display: flex;
      flex-direction: column;
      gap: 12px;
      margin-bottom: 20px;
    }

    .exam-btn-group {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
      gap: 8px;
    }

    .exam-btn {
      padding: 8px 12px;
      border-radius: 8px;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-secondary);
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      text-align: center;
      transition: all 0.15s ease;
      box-shadow: var(--card-shadow);
    }

    .exam-btn:hover { border-color: var(--border-strong); color: var(--text-primary); }

    .exam-btn.active {
      border-color: var(--accent-primary);
      background: var(--accent-subtle);
      color: var(--accent-primary);
    }

    .filter-and-tools {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }

    .subj-chips-scroll {
      display: flex;
      gap: 6px;
      overflow-x: auto;
      scrollbar-width: none;
      -webkit-overflow-scrolling: touch;
      padding-bottom: 2px;
    }
    .subj-chips-scroll::-webkit-scrollbar { display: none; }

    .filter-pill {
      padding: 5px 12px;
      border-radius: 16px;
      font-size: 12px;
      font-weight: 600;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-secondary);
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s ease;
    }

    .filter-pill:hover { border-color: var(--border-strong); color: var(--text-primary); }

    .filter-pill.active {
      background: var(--text-primary);
      color: var(--bg-surface);
      border-color: var(--text-primary);
    }

    .tools-wrap {
      display: flex;
      gap: 6px;
    }

    .tool-btn {
      padding: 5px 10px;
      border-radius: 6px;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-secondary);
      font-size: 11.5px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
    }

    .tool-btn:hover { background: var(--bg-subtle); color: var(--text-primary); }
    .tool-btn.active { background: var(--urgent-bg); color: var(--urgent-text); border-color: var(--urgent-border); }

    /* 풀이 도구 막대: 보기 방식 · 문제 섞기 (PC·모바일 공통, 항상 보임) */
    .quiz-toolbar {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 14px;
    }

    .view-switch {
      display: inline-flex;
      padding: 3px;
      gap: 2px;
      border-radius: 8px;
      background: var(--bg-subtle);
      border: 1px solid var(--border-default);
    }

    .view-btn {
      padding: 6px 12px;
      border: 0;
      border-radius: 6px;
      background: transparent;
      color: var(--text-secondary);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      transition: background-color 0.15s ease, color 0.15s ease;
      white-space: nowrap;
    }

    .view-btn.active { background: var(--bg-surface); color: var(--text-primary); box-shadow: var(--card-shadow); }

    .quiz-toolbar .tool-btn { padding: 7px 11px; font-size: 12px; }
    .toolbar-spacer { flex: 1 1 auto; }

    .focus-nav {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 8px 12px;
      border: 1px solid var(--border-default);
      border-radius: 10px;
      background: var(--bg-surface);
    }

    /* hidden 속성이 클래스의 display 값을 이기도록 고정 (한 문제씩 모드가 아닐 때 숨김) */
    .focus-nav[hidden],
    .quiz-toolbar[hidden] { display: none !important; }

    .focus-nav + .questions-list { margin-top: 12px; }
    .focus-nav-below { margin-top: 12px; }

    .focus-progress {
      font-size: 12.5px;
      font-weight: 600;
      color: var(--text-secondary);
      font-variant-numeric: tabular-nums;
    }

    .focus-btn {
      padding: 7px 14px;
      border-radius: 8px;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-primary);
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
    }

    .focus-btn:disabled { opacity: 0.4; cursor: default; }

    @media (max-width: 640px) {
      .quiz-toolbar { gap: 6px; }
      .view-btn { padding: 6px 10px; }
      .quiz-toolbar .tool-btn { padding: 7px 9px; }
      .focus-btn { padding: 7px 10px; }
    }

    /* Question Cards */
    .questions-list {
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .q-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 12px;
      padding: 20px;
      box-shadow: var(--card-shadow);
      transition: border-color 0.15s ease;
    }

    .q-meta {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 10px;
    }

    .q-badge {
      font-size: 11px;
      font-weight: 600;
      padding: 2px 7px;
      border-radius: 4px;
      background: var(--bg-subtle);
      color: var(--text-secondary);
      border: 1px solid var(--border-default);
    }

    .q-num {
      font-size: 12px;
      font-weight: 700;
      color: var(--accent-primary);
      margin-left: auto;
    }

    .q-prompt {
      font-size: 15px;
      font-weight: 700;
      line-height: 1.6;
      color: var(--text-primary);
      margin-bottom: 16px;
      white-space: pre-wrap;
    }

    .choices-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .choice-row {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      padding: 10px 14px;
      border-radius: 8px;
      border: 1px solid var(--border-default);
      background: var(--bg-page);
      color: var(--text-primary);
      cursor: pointer;
      font-size: 13.5px;
      line-height: 1.5;
      transition: all 0.15s ease;
    }

    .choice-row:hover {
      border-color: var(--accent-primary);
      background: var(--accent-subtle);
    }

    .choice-circle {
      width: 22px;
      height: 22px;
      border-radius: 50%;
      background: var(--bg-surface);
      border: 1px solid var(--border-strong);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 11px;
      font-weight: 700;
      color: var(--text-secondary);
      flex-shrink: 0;
      margin-top: 1px;
    }

    .choice-text { flex: 1; }

    /* Answer States */
    .choice-row.correct {
      border-color: #10b981 !important;
      background: var(--success-bg) !important;
      color: var(--success-text) !important;
      font-weight: 600;
    }
    .choice-row.correct .choice-circle {
      background: #10b981;
      border-color: #10b981;
      color: #ffffff;
    }

    .choice-row.wrong {
      border-color: #ef4444 !important;
      background: var(--urgent-bg) !important;
      color: var(--urgent-text) !important;
    }
    .choice-row.wrong .choice-circle {
      background: #ef4444;
      border-color: #ef4444;
      color: #ffffff;
    }

    /* Explanation Box */
    .exp-box {
      margin-top: 14px;
      padding: 12px 14px;
      border-radius: 8px;
      background: var(--bg-subtle);
      border: 1px solid var(--border-default);
      font-size: 12.5px;
      line-height: 1.6;
      display: none;
    }
    .exp-box.show { display: block; }
    .exp-header { font-weight: 700; margin-bottom: 4px; display: flex; align-items: center; gap: 6px; }
    .exp-header.correct { color: #10b981; }
    .exp-header.wrong { color: #ef4444; }

    /* Review Queue (오답·북마크 간격 반복) */
    .mode-count {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 17px;
      height: 17px;
      padding: 0 4px;
      border-radius: 9px;
      background: var(--urgent-bg);
      border: 1px solid var(--urgent-border);
      color: var(--urgent-text);
      font-size: 10px;
      font-weight: 700;
      line-height: 1;
    }
    .mode-count.is-zero { display: none; }

    .review-section {
      display: none;
      flex-direction: column;
      gap: 16px;
    }

    .review-hero {
      display: flex;
      flex-direction: column;
      gap: 14px;
      padding: 20px;
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 12px;
      box-shadow: var(--card-shadow);
    }
    .review-hero .hero-pill { margin-bottom: 8px; }
    .review-hero-title {
      font-size: 20px;
      font-weight: 700;
      letter-spacing: -0.03em;
      line-height: 1.35;
      color: var(--text-primary);
    }
    .review-hero-title strong { color: var(--accent-primary); font-weight: 700; }
    .review-hero-desc {
      margin-top: 6px;
      font-size: 12.5px;
      line-height: 1.6;
      color: var(--text-secondary);
    }
    .review-metrics {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 8px;
    }
    .review-metric {
      display: flex;
      flex-direction: column;
      gap: 2px;
      padding: 10px 12px;
      background: var(--bg-subtle);
      border-radius: 10px;
      min-width: 0;
    }
    .review-metric span {
      font-size: 11.5px;
      font-weight: 600;
      color: var(--text-muted);
      white-space: nowrap;
    }
    .review-metric strong {
      font-size: 18px;
      font-weight: 700;
      letter-spacing: -0.02em;
      color: var(--text-primary);
    }
    .review-tabs {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }
    .review-tab {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 12px;
      border-radius: 20px;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-secondary);
      font-family: inherit;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease;
    }
    .review-tab:hover { border-color: var(--text-muted); color: var(--text-primary); }
    .review-tab.active {
      background: var(--text-primary);
      border-color: var(--text-primary);
      color: var(--bg-page);
    }
    .review-tab-count {
      font-size: 11px;
      font-weight: 700;
      padding: 1px 5px;
      border-radius: 8px;
      background: var(--bg-subtle);
      color: var(--text-secondary);
    }
    .review-tab.active .review-tab-count {
      background: rgba(148, 163, 184, 0.28);
      color: inherit;
    }
    .review-stage {
      font-size: 11px;
      font-weight: 600;
      color: var(--text-muted);
      white-space: nowrap;
    }
    .review-next {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-top: 10px;
      padding-top: 10px;
      border-top: 1px solid var(--border-default);
      font-size: 12px;
      color: var(--text-secondary);
    }
    .review-next strong { color: var(--text-primary); font-weight: 700; }
    .review-card.is-done { border-color: var(--border-strong); }
    .review-card.is-done .q-prompt { color: var(--text-primary); }
    .review-empty {
      padding: 36px 16px;
      text-align: center;
      font-size: 13px;
      line-height: 1.7;
      color: var(--text-muted);
      background: var(--bg-surface);
      border: 1px dashed var(--border-strong);
      border-radius: 12px;
    }
    .review-empty strong { color: var(--text-primary); font-weight: 700; }

    /* Summary Note Cards */
    .summary-section {
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    .summary-card {
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 12px;
      padding: 20px;
      box-shadow: var(--card-shadow);
    }

    .summary-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 12px;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--border-default);
    }

    .summary-title {
      font-size: 16px;
      font-weight: 700;
      color: var(--text-primary);
    }

    .summary-badge {
      font-size: 11px;
      font-weight: 600;
      padding: 2px 7px;
      border-radius: 4px;
      white-space: nowrap;
      flex-shrink: 0;
      background: var(--accent-subtle);
      color: var(--accent-primary);
      border: 1px solid rgba(37, 99, 235, 0.2);
    }
    .summary-badge.badge-term {
      background: rgba(147, 51, 234, 0.1);
      color: #a855f7;
      border: 1px solid rgba(147, 51, 234, 0.25);
    }
    .summary-badge.badge-content {
      background: var(--accent-subtle);
      color: var(--accent-primary);
      border: 1px solid rgba(37, 99, 235, 0.2);
    }
    .summary-subtag {
      font-size: 11px;
      padding: 2px 6px;
      border-radius: 4px;
      background: var(--border-default);
      color: var(--text-muted);
      margin-left: 8px;
      font-weight: 500;
      vertical-align: middle;
    }

    .summary-toolbar {
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-bottom: 16px;
    }
    .summary-search-box {
      width: 100%;
      padding: 10px 14px;
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 8px;
      color: var(--text-primary);
      font-size: 13.5px;
      outline: none;
      transition: border-color 0.15s ease;
      box-sizing: border-box;
    }
    .summary-search-box:focus {
      border-color: var(--accent-primary);
    }
    .summary-section-note {
      font-size: 12px;
      color: var(--text-muted);
      letter-spacing: -0.01em;
      margin: -6px 0 14px;
      line-height: 1.5;
    }
    .summary-chips-scroll {
      display: flex;
      gap: 6px;
      overflow-x: auto;
      padding-bottom: 4px;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
    }
    .summary-chips-scroll::-webkit-scrollbar { display: none; }
    .summary-chip-btn {
      padding: 6px 12px;
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 20px;
      color: var(--text-secondary);
      font-size: 12px;
      font-weight: 500;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.15s ease;
    }
    .summary-chip-btn:hover {
      border-color: var(--text-muted);
      color: var(--text-primary);
    }
    .summary-chip-btn.active {
      background: var(--text-primary);
      color: var(--bg-page);
      border-color: var(--text-primary);
      font-weight: 600;
    }

    .summary-topic {
      margin-bottom: 14px;
    }
    .summary-topic:last-child { margin-bottom: 0; }

    .summary-topic-title {
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text-primary);
      margin-bottom: 6px;
    }

    .summary-topic ul {
      list-style: none;
      padding-left: 0;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }

    .summary-topic li {
      font-size: 12.5px;
      color: var(--text-secondary);
      line-height: 1.6;
      padding-left: 12px;
      position: relative;
    }
    .summary-topic li::before {
      content: "•";
      position: absolute;
      left: 0;
      color: var(--accent-primary);
    }

    /* Custom AI Banner */
    .custom-section { display: none; }
    .custom-hero-banner {
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 12px;
      padding: 20px;
      margin-bottom: 16px;
      box-shadow: var(--card-shadow);
    }
    .custom-hero-title { font-size: 16px; font-weight: 700; color: var(--text-primary); margin-bottom: 6px; display: flex; align-items: center; gap: 8px; }
    .custom-hero-desc { font-size: 13px; color: var(--text-secondary); line-height: 1.6; }

    .custom-guide-card {
      background: var(--bg-subtle);
      border: 1px solid var(--border-default);
      border-radius: 10px;
      padding: 14px 16px;
      margin-bottom: 20px;
      display: flex;
      gap: 12px;
      align-items: flex-start;
    }
    .custom-guide-icon { font-size: 10.5px; font-weight: 700; color: var(--accent-primary); background: var(--accent-subtle); border-radius: 6px; padding: 3px 7px; line-height: 1.3; flex-shrink: 0; }
    .custom-guide-title { font-size: 13.5px; font-weight: 700; color: var(--text-primary); margin-bottom: 4px; }
    .custom-guide-text { font-size: 12px; color: var(--text-secondary); line-height: 1.5; }

    /* ===== 2차 UI/UX: PC 좌측 학습 탐색 레일 · 모바일 콤팩트 드로어 ===== */
    .study-overview {
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 24px;
      margin-bottom: 20px;
    }
    .study-overview-copy { min-width: 0; }
    .study-overview .hero-pill { margin-bottom: 10px; }
    .study-overview .hero-title { margin-bottom: 6px; }
    .study-overview .hero-desc { margin-bottom: 0; }

    .study-progress {
      flex: 0 0 auto;
      width: 372px;
      max-width: 100%;
      padding: 12px 14px 13px;
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 14px;
      box-shadow: var(--card-shadow);
    }
    .study-progress-head { display: flex; align-items: baseline; justify-content: space-between; gap: 8px; margin-bottom: 7px; }
    .study-progress-title { font-size: 11.5px; font-weight: 600; color: var(--text-muted); }
    .study-progress-pct { font-size: 15px; font-weight: 700; letter-spacing: -0.03em; color: var(--accent-primary); font-variant-numeric: tabular-nums; }
    .study-progress-track { height: 6px; border-radius: 999px; background: var(--bg-subtle); overflow: hidden; }
    .study-progress-fill {
      display: block;
      width: 0;
      height: 100%;
      border-radius: 999px;
      background: var(--accent-primary);
      transition: width 240ms cubic-bezier(0.2, 0.8, 0.2, 1);
    }
    .study-kpis { display: flex; gap: 12px; margin-top: 11px; }
    .study-kpi { flex: 1 1 0; min-width: 0; }
    .study-kpi-label { display: block; font-size: 10.5px; font-weight: 600; color: var(--text-muted); margin-bottom: 1px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .study-kpi-value { font-size: 16px; font-weight: 700; letter-spacing: -0.03em; color: var(--text-primary); font-variant-numeric: tabular-nums; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; display: block; }

    /* 진행 초기화: 진행률 카드 안에서 범위를 고르는 2단계 인라인 확인(브라우저 confirm 미사용) */
    .study-progress-actions {
      display: flex;
      align-items: center;
      justify-content: flex-end;
      gap: 8px;
      margin-top: 10px;
      padding-top: 9px;
      border-top: 1px solid var(--border-default);
    }
    .study-reset-toggle {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 5px 10px;
      border: 1px solid var(--border-default);
      border-radius: 8px;
      background: var(--bg-surface);
      color: var(--text-secondary);
      font-family: inherit;
      font-size: 11.5px;
      font-weight: 600;
      letter-spacing: -0.01em;
      cursor: pointer;
      transition: background 0.15s, color 0.15s, border-color 0.15s;
    }
    .study-reset-toggle:hover { background: var(--bg-subtle); color: var(--text-primary); }
    .study-reset-toggle[aria-expanded="true"] { background: var(--bg-subtle); color: var(--text-primary); border-color: var(--text-muted); }
    .study-reset-toggle:focus-visible { outline: 2px solid var(--accent-primary); outline-offset: 2px; }

    .study-reset-panel { margin-top: 10px; padding-top: 9px; border-top: 1px solid var(--border-default); }
    .study-reset-panel[hidden] { display: none; }
    .study-reset-title { font-size: 12px; font-weight: 700; color: var(--text-primary); margin: 0 0 3px; }
    .study-reset-desc { font-size: 11px; color: var(--text-muted); line-height: 1.5; margin: 0 0 9px; }
    .study-reset-options { display: flex; flex-direction: column; gap: 6px; }
    .study-reset-opt {
      display: flex;
      flex-direction: column;
      gap: 2px;
      width: 100%;
      padding: 9px 11px;
      border: 1px solid var(--border-default);
      border-radius: 10px;
      background: var(--bg-surface);
      font-family: inherit;
      text-align: left;
      cursor: pointer;
      transition: background 0.15s, border-color 0.15s;
    }
    .study-reset-opt:hover { background: var(--bg-subtle); }
    .study-reset-opt:focus-visible { outline: 2px solid var(--accent-primary); outline-offset: 2px; }
    .study-reset-opt:disabled { cursor: default; background: var(--bg-subtle); }
    .study-reset-opt-title { font-size: 12.5px; font-weight: 700; color: var(--text-primary); letter-spacing: -0.02em; }
    .study-reset-opt-desc { font-size: 11px; color: var(--text-secondary); line-height: 1.45; }
    .study-reset-opt:disabled .study-reset-opt-title { color: var(--text-muted); }
    .study-reset-opt:disabled .study-reset-opt-desc { color: var(--text-muted); }
    .study-reset-opt.is-danger { border-color: var(--urgent-border); }
    .study-reset-opt.is-danger .study-reset-opt-title { color: var(--urgent-text); }
    .study-reset-opt.is-danger:hover { background: var(--urgent-bg); }
    .study-reset-opt.is-danger:focus-visible { outline-color: var(--urgent-text); }
    .study-reset-foot { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-top: 8px; }
    .study-reset-cancel {
      margin-left: auto;
      padding: 4px 2px;
      border: 0;
      background: none;
      color: var(--text-muted);
      font-family: inherit;
      font-size: 11.5px;
      font-weight: 600;
      cursor: pointer;
    }
    .study-reset-cancel:hover { color: var(--text-primary); }
    .study-reset-status {
      margin: 8px 0 0;
      font-size: 11.5px;
      font-weight: 600;
      line-height: 1.45;
      color: var(--accent-primary);
    }
    .study-reset-status[hidden] { display: none; }

    .study-layout {
      display: grid;
      grid-template-columns: 272px minmax(0, 1fr);
      gap: 24px;
      align-items: start;
    }
    .study-main { min-width: 0; }

    .study-rail {
      position: sticky;
      top: 76px;
      display: flex;
      flex-direction: column;
      gap: 15px;
      padding: 16px;
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 14px;
      box-shadow: var(--card-shadow);
      max-height: calc(100vh - 96px);
      overflow-y: auto;
    }
    .study-rail-head { display: none; }
    .study-rail-section { display: flex; flex-direction: column; gap: 8px; }
    .study-rail-section[hidden] { display: none; }
    .study-rail-label { display: flex; align-items: center; gap: 6px; font-size: 11.5px; font-weight: 700; color: var(--text-muted); letter-spacing: 0.01em; }
    .study-rail-badge { font-size: 10.5px; font-weight: 600; color: var(--accent-primary); background: var(--accent-subtle); border-radius: 5px; padding: 1px 5px; }
    .study-rail .category-bar { flex-wrap: wrap; overflow: visible; }
    .study-rail .cat-chip { font-size: 12px; padding: 6px 9px; }
    .study-rail .mode-nav-grid { grid-template-columns: 1fr; gap: 4px; }
    .study-rail .mode-btn { justify-content: flex-start; white-space: normal; text-align: left; padding: 8px 10px; font-size: 12.5px; }
    .study-rail .exam-btn-group { grid-template-columns: 1fr; }
    .study-rail .exam-btn { text-align: left; white-space: normal; font-size: 12.5px; padding: 7px 9px; }
    .study-rail .subj-chips-scroll { flex-wrap: wrap; overflow: visible; }
    .study-rail .filter-pill { font-size: 12px; padding: 5px 9px; }
    .study-rail .tools-wrap { flex-wrap: wrap; gap: 6px; }
    .study-rail .tool-btn { font-size: 12px; padding: 6px 10px; }

    .study-apply-btn {
      display: none;
      align-items: center;
      justify-content: center;
      gap: 6px;
      width: 100%;
      padding: 12px;
      border: 0;
      border-radius: 11px;
      background: var(--accent-primary);
      color: #ffffff;
      font-family: inherit;
      font-size: 14px;
      font-weight: 700;
      cursor: pointer;
      margin-top: auto;
    }
    .study-apply-btn:active { transform: scale(0.98); }

    .study-mobile-bar { display: none; }
    .study-mobile-subj { display: none; }
    .study-filter-btn {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      flex: 0 0 auto;
      padding: 9px 12px;
      border-radius: 10px;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      font-family: inherit;
      font-size: 13px;
      font-weight: 600;
      color: var(--text-primary);
      cursor: pointer;
    }
    .study-filter-badge {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 18px;
      height: 18px;
      padding: 0 5px;
      border-radius: 9px;
      background: var(--accent-primary);
      color: #ffffff;
      font-size: 10.5px;
      font-weight: 700;
    }
    .study-filter-badge.is-zero { display: none; }
    .study-backdrop { display: none; }
    .study-rail-close { display: none; }

    /* 문제 카드 북마크 */
    .q-mark {
      margin-left: auto;
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-muted);
      font-family: inherit;
      font-size: 11px;
      font-weight: 600;
      padding: 3px 8px;
      border-radius: 6px;
      cursor: pointer;
      white-space: nowrap;
    }
    .q-mark:hover { color: var(--text-primary); border-color: var(--border-strong); }
    .q-mark.is-on { color: var(--accent-primary); border-color: var(--accent-primary); background: var(--accent-subtle); }

    @media (min-width: 1024px) {
      .main-wrap { max-width: 1300px; }
    }

    /* Footer */
    footer {
      margin-top: 60px;
      text-align: center;
      font-size: 12px;
      color: var(--text-muted);
      line-height: 1.8;
    }

    /* Responsive & Mobile Polish */
    .btn-text-mobile { display: none; }
    .btn-text-full { display: inline; }

    @media (max-width: 640px) {
      .nav-container {
        padding: 0 12px;
        height: 54px;
        gap: 6px;
      }
      .brand-name {
        font-size: 15px;
      }
      .brand-logo-img {
        width: 24px;
        height: 24px;
      }
      .nav-tabs {
        margin-left: 6px;
        gap: 4px;
      }
      .nav-tab-item {
        padding: 4px 8px;
        font-size: 11.5px;
        border-radius: 14px;
      }
      .update-meta {
        display: none !important;
      }
      .nav-actions a.icon-btn {
        display: none;
      }
      .main-wrap {
        padding: 16px 12px 60px;
      }
      .hero {
        margin-bottom: 16px;
      }
      .hero-title {
        font-size: 20px;
        letter-spacing: -0.03em;
      }
      .hero-desc {
        font-size: 12.5px;
        line-height: 1.5;
      }
      .stats-grid {
        grid-template-columns: repeat(2, 1fr);
        gap: 8px;
      }
      .stat-card {
        padding: 10px 12px;
      }
      .stat-label {
        font-size: 11px;
        white-space: nowrap;
      }
      .stat-val {
        font-size: 18px;
      }
      .mode-nav-grid {
        gap: 4px;
        padding: 3px;
      }
      /* 모드 4개(복습 큐 추가): 좁은 화면에서도 한 줄을 유지한다 */
      .mode-btn {
        padding: 7px 4px;
        font-size: 11.5px;
        gap: 4px;
      }
      .btn-text-full {
        display: none !important;
      }
      .btn-text-mobile {
        display: inline !important;
      }
      .exam-btn-group {
        grid-template-columns: repeat(2, 1fr);
        gap: 6px;
      }
      .exam-btn {
        padding: 7px 6px;
        font-size: 12px;
      }
      .q-card {
        padding: 16px 14px;
      }
      /* 좁은 화면에서는 회차 배지를 접어 제목·북마크가 한 줄에 남게 한다(회차는 상단 칩에 표시). */
      .q-meta { gap: 6px; }
      .q-meta .q-badge:first-child { display: none; }
      .q-mark { font-size: 10.5px; padding: 2px 7px; }
      .review-hero { padding: 16px 14px; gap: 12px; }
      .review-hero-title { font-size: 17px; }
      .review-hero-desc { font-size: 12px; }
      .review-metrics { gap: 6px; }
      .review-metric { padding: 8px 10px; }
      .review-metric strong { font-size: 16px; }
      .review-tab { padding: 6px 10px; font-size: 12px; }
      .review-next { font-size: 11.5px; }
      .q-prompt {
        font-size: 14px;
        line-height: 1.55;
      }
      .choice-row {
        padding: 9px 10px;
        font-size: 13px;
      }
      .choice-circle {
        width: 20px;
        height: 20px;
        font-size: 11px;
        margin-top: 1px;
      }
      .summary-card {
        padding: 16px 14px;
      }
      .summary-header {
        align-items: flex-start;
        gap: 8px;
      }
      .summary-title {
        font-size: 14.5px;
        line-height: 1.45;
        min-width: 0;
      }
      .summary-badge {
        font-size: 10px;
        padding: 2px 6px;
      }
    }

    /* 내비게이션 3탭 수용: 좁은 화면에서는 브랜드 텍스트 숨김 */
    @media (max-width: 560px) {
      .brand-name {
        display: none;
      }
    }

    @media (max-width: 430px) {
      .nav-container {
        padding: 0 10px;
        height: 52px;
        gap: 6px;
      }
      .brand-logo-img {
        width: 22px;
        height: 22px;
      }
      .nav-tabs {
        margin-left: 2px;
        gap: 2px;
      }
      .nav-tab-item {
        padding: 4px 6px;
        font-size: 10.5px;
        border-radius: 12px;
        letter-spacing: -0.03em;
      }
      .nav-actions .icon-btn {
        width: 30px;
        height: 30px;
      }
    }

    /* 내비게이션 8탭(피싱 레이더 추가) 대응: 넘침 없이 한 줄 유지 */
    @media (max-width: 1440px) {
      .nav-container { max-width: 1360px; padding: 0 16px; }
      .nav-tabs { gap: 4px; margin-left: 8px; }
      .nav-tab-item { padding: 4px 8px; font-size: 11.5px; }
    }

    @media (max-width: 1024px) {
      .nav-brand { min-width: 0; }
      .nav-tabs { flex: 1 1 auto; min-width: 0; overflow-x: auto; white-space: nowrap; scrollbar-width: none; -ms-overflow-style: none; }
      .nav-tabs::-webkit-scrollbar { display: none; }
      .nav-tab-item { padding: 4px 7px; font-size: 11px; }
    }

    @media (max-width: 430px) {
      .nav-container { padding: 0 8px; gap: 4px; }
      .nav-tabs { margin-left: 2px; gap: 1px; }
      .nav-tab-item { padding: 4px 5px; font-size: 10px; border-radius: 11px; letter-spacing: -0.045em; }
      .nav-actions { gap: 4px; }
      .nav-actions .icon-btn { width: 28px; height: 28px; }
    }

    /* ===== 2차 UI/UX: 태블릿·모바일 — 과목·모드 칩은 상단, 회차·보기는 드로어 ===== */
    @media (max-width: 1023px) {
      .main-wrap { padding: 18px 14px 84px; }
      .study-overview { flex-direction: column; align-items: stretch; gap: 12px; margin-bottom: 14px; }
      .study-overview .hero-desc { display: none; }
      .study-progress { width: 100%; padding: 11px 12px 12px; }
      .study-layout { grid-template-columns: minmax(0, 1fr); gap: 0; }

      .study-mobile-bar { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
      .study-mobile-mode { flex: 1 1 auto; min-width: 0; }
      .study-mobile-mode .mode-nav-grid { margin-bottom: 0; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 3px; padding: 3px; }
      .study-mobile-mode .mode-btn { justify-content: center; padding: 7px 3px; font-size: 11.5px; gap: 4px; }
      @media (max-width: 380px) {
        /* 320px 기준: 모드 4개는 라벨이 뭉개지지 않게 2줄로 나눈다 */
        .study-mobile-mode .mode-nav-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        .study-mobile-mode .mode-btn { padding: 7px 4px; font-size: 11.5px; gap: 4px; }
      }
      .study-mobile-mode .btn-text-full { display: none !important; }
      .study-mobile-mode .btn-text-mobile { display: inline !important; }
      .study-mobile-subj { display: flex; margin-bottom: 10px; }
      .study-mobile-subj .subj-chips-scroll { flex: 1 1 auto; min-width: 0; }

      .study-rail {
        position: fixed;
        left: 0;
        right: 0;
        bottom: 0;
        top: auto;
        z-index: 90;
        max-height: 86vh;
        overflow-y: auto;
        border-radius: 20px 20px 0 0;
        border-bottom: 0;
        padding: 8px 18px calc(22px + env(safe-area-inset-bottom));
        box-shadow: 0 -18px 40px -22px rgba(15, 23, 42, 0.4);
        transform: translateY(100%);
        visibility: hidden;
        transition: transform 240ms cubic-bezier(0.2, 0.8, 0.2, 1), visibility 0s linear 240ms;
      }
      .study-rail.is-open {
        transform: translateY(0);
        visibility: visible;
        transition: transform 240ms cubic-bezier(0.2, 0.8, 0.2, 1), visibility 0s;
      }
      .study-rail-head { display: flex; align-items: center; justify-content: space-between; padding: 8px 0 4px; }
      .study-rail-head strong { font-size: 16px; font-weight: 700; letter-spacing: -0.03em; }
      .study-rail-close {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 34px;
        height: 34px;
        border: 1px solid var(--border-default);
        border-radius: 10px;
        background: var(--bg-page);
        color: var(--text-secondary);
        cursor: pointer;
      }
      .study-rail-close svg { width: 16px; height: 16px; }
      .study-rail .category-bar { flex-wrap: wrap; overflow: visible; }
      .study-rail .cat-chip { flex: 0 0 auto; font-size: 11.5px; padding: 6px 8px; }
      .study-rail .exam-btn-group { grid-template-columns: repeat(2, 1fr); }
      .study-rail .subj-chips-scroll { flex-wrap: nowrap; overflow-x: auto; }
      .study-rail .filter-pill { flex: 0 0 auto; }
      .study-apply-btn { display: inline-flex; }

      .study-backdrop {
        display: block;
        position: fixed;
        inset: 0;
        z-index: 89;
        background: rgba(15, 23, 42, 0.44);
        opacity: 0;
        transition: opacity 200ms cubic-bezier(0.2, 0.8, 0.2, 1);
      }
      .study-backdrop.is-open { opacity: 1; }
      .study-backdrop[hidden] { display: none; }
      body.study-rail-open { overflow: hidden; }
    }

    /* ---- CPPG 잠금 (AES-256-GCM · 브라우저에서만 복호화) ---- */
    .cppg-lock { padding: 8px 0 40px; }
    .cppg-lock[hidden] { display: none; }
    .cppg-lock-card {
      max-width: 520px;
      margin: 0 auto;
      padding: 32px 28px 26px;
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: 16px;
      box-shadow: var(--card-shadow);
    }
    .cppg-lock-icon {
      width: 44px;
      height: 44px;
      display: flex;
      align-items: center;
      justify-content: center;
      border-radius: 12px;
      background: var(--accent-subtle);
      color: var(--accent-primary);
      margin-bottom: 18px;
    }
    .cppg-lock-title { font-size: 19px; font-weight: 700; color: var(--text-primary); letter-spacing: -0.01em; }
    .cppg-lock-desc { margin-top: 8px; font-size: 13.5px; line-height: 1.6; color: var(--text-secondary); }
    .cppg-lock-form { margin-top: 22px; }
    .cppg-lock-label { display: block; font-size: 12px; font-weight: 600; color: var(--text-muted); margin-bottom: 7px; }
    .cppg-lock-row { display: flex; gap: 8px; }
    .cppg-lock-input {
      flex: 1 1 auto;
      min-width: 0;
      height: 46px;
      padding: 0 14px;
      font-family: inherit;
      font-size: 15px;
      letter-spacing: 0.02em;
      color: var(--text-primary);
      background: var(--bg-subtle);
      border: 1px solid var(--border-default);
      border-radius: 11px;
      outline: none;
      transition: border-color .15s ease, background .15s ease, box-shadow .15s ease;
    }
    .cppg-lock-input::placeholder { color: var(--text-muted); }
    .cppg-lock-input:focus { border-color: var(--accent-primary); background: var(--bg-surface); box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12); }
    .cppg-lock-input[aria-invalid="true"] { border-color: var(--urgent-border); background: var(--urgent-bg); }
    .cppg-lock-btn {
      flex: 0 0 auto;
      height: 46px;
      padding: 0 22px;
      font-family: inherit;
      font-size: 14.5px;
      font-weight: 700;
      color: #fff;
      background: var(--accent-primary);
      border: 0;
      border-radius: 11px;
      cursor: pointer;
      transition: background .15s ease;
    }
    .cppg-lock-btn:hover { background: var(--accent-hover); }
    .cppg-lock-btn:disabled { opacity: .6; cursor: default; }
    .cppg-lock-status { min-height: 18px; margin-top: 9px; font-size: 12.5px; color: var(--text-muted); }
    .cppg-lock-status.is-error { color: var(--urgent-text); }
    .cppg-lock-foot { margin-top: 20px; padding-top: 16px; border-top: 1px solid var(--border-subtle); font-size: 12px; line-height: 1.6; color: var(--text-muted); }
    @media (max-width: 640px) {
      .cppg-lock-card { padding: 26px 20px 22px; border-radius: 14px; }
      .cppg-lock-title { font-size: 17.5px; }
      .cppg-lock-row { flex-direction: column; }
      .cppg-lock-btn { width: 100%; }
    }
  </style>
</head>
<body>

  <!-- Global Nav (index.html과 100% 동일 구조) -->
  <header class="navbar">
    <div class="nav-container">
      <div class="nav-brand">
        <a href="index.html" style="display:flex;align-items:center;gap:8px;text-decoration:none;color:inherit;">
          <img src="logo.png" alt="Infosec Archive 로고" class="brand-logo-img">
          <span class="brand-name">Infosec Archive</span>
        </a>
        <div class="nav-tabs">
          <a href="index.html" class="nav-tab-item">채용공고</a>
          <a href="study.html" class="nav-tab-item active">시험 공부</a>
          <a href="ai.html" class="nav-tab-item">AI 트렌드</a>
          <a href="cve.html" class="nav-tab-item">CVE 리포트</a>
          <a href="outfit.html" class="nav-tab-item">옷차림</a>
          <a href="wargame.html" class="nav-tab-item">워게임</a>
          <a href="tools.html" class="nav-tab-item">실무 유틸</a>
          <a href="radar.html" class="nav-tab-item">피싱 레이더</a>
          <a href="pick.html" class="nav-tab-item">오늘 뭐 먹지</a>
          <a href="clue.html" class="nav-tab-item">3단서 추리</a>
          <a href="mission.html" class="nav-tab-item">퇴근길 미션</a>
          <a href="chart.html" class="nav-tab-item">차트 추리실</a>
        </div>
      </div>

      <div class="nav-actions">
        <div class="update-meta">
          <span class="live-dot"></span>
          <span>스터디 허브</span>
        </div>
        <button class="icon-btn" id="themeToggle" title="화면 테마 전환" aria-label="화면 테마 전환">
          <svg id="moonIcon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
          <svg id="sunIcon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="display:none;"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
        </button>
      </div>
    </div>
  </header>

  <script>
    // 좁은 화면에서 현재 페이지 탭이 가려지지 않도록 탭 영역만 살짝 스크롤한다.
    (function () {
      function keepActiveTabVisible() {
        var box = document.querySelector('.nav-tabs');
        if (!box) return;
        var act = box.querySelector('.nav-tab-item.active');
        if (!act || box.scrollWidth <= box.clientWidth) return;
        var br = box.getBoundingClientRect();
        var ar = act.getBoundingClientRect();
        if (ar.right > br.right) box.scrollLeft += (ar.right - br.right) + 8;
        else if (ar.left < br.left) box.scrollLeft -= (br.left - ar.left) + 8;
      }
      if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', keepActiveTabVisible);
      else keepActiveTabVisible();
      window.addEventListener('resize', keepActiveTabVisible);
    })();
  </script>

  <div class="main-wrap">

    <!-- Overview · 진행률 KPI -->
    <section class="study-overview">
      <div class="study-overview-copy">
        <span class="hero-pill">자격증 시험 대비 · 핵심 문제 풀이</span>
        <h1 class="hero-title" id="pageMainTitle">CPPG 실전 모의고사 5회 430제 · 핵심 요약집 125선</h1>
        <p class="hero-desc" id="pageMainDesc">실전 모의고사 1~5회 400문항 + AI 개인정보보호 특강 30문항 즉시 채점, 문제 섞기·한 문제씩 풀기, 5과목 핵심정리 35선 + 공식 가이드라인 15선 + AI 특강 12선 + 용어·조문 사전 63선 검색 및 파일/URL 맞춤 분석</p>
      </div>
      <div class="study-progress" id="studyProgress">
        <div class="study-progress-head">
          <span class="study-progress-title">학습 진행률</span>
          <span class="study-progress-pct" id="progressPct">0%</span>
        </div>
        <div class="study-progress-track" role="progressbar" aria-label="학습 진행률" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="progressBar">
          <span class="study-progress-fill" id="progressFill"></span>
        </div>
        <div class="study-kpis">
          <div class="study-kpi"><span class="study-kpi-label">회차 문항</span><strong class="study-kpi-value" id="topTotal">0</strong></div>
          <div class="study-kpi"><span class="study-kpi-label">푼 문제</span><strong class="study-kpi-value" id="topSolved">0</strong></div>
          <div class="study-kpi"><span class="study-kpi-label">정답</span><strong class="study-kpi-value" id="topCorrect">0</strong></div>
          <div class="study-kpi"><span class="study-kpi-label">정답률</span><strong class="study-kpi-value" id="topRate">0%</strong></div>
        </div>
        <div class="study-progress-actions">
          <button type="button" class="study-reset-toggle" id="studyResetToggle" data-action="reset-open" aria-expanded="false" aria-controls="studyResetPanel">진행 초기화</button>
        </div>
        <div class="study-reset-panel" id="studyResetPanel" hidden>
          <p class="study-reset-title" id="studyResetTitle">어디까지 초기화할까요?</p>
          <p class="study-reset-desc">기록은 이 브라우저에만 저장됩니다. 초기화한 기록은 되돌릴 수 없습니다.</p>
          <div class="study-reset-options">
            <button type="button" class="study-reset-opt" data-action="reset-scope" data-scope="round" aria-describedby="studyResetRoundDesc">
              <span class="study-reset-opt-title" id="studyResetRoundTitle">현재 회차만 초기화</span>
              <span class="study-reset-opt-desc" id="studyResetRoundDesc">현재 회차의 풀이·오답·북마크·복습 기록을 지웁니다.</span>
            </button>
            <button type="button" class="study-reset-opt is-danger" data-action="reset-scope" data-scope="all" aria-describedby="studyResetAllDesc">
              <span class="study-reset-opt-title">시험공부 전체 초기화</span>
              <span class="study-reset-opt-desc" id="studyResetAllDesc">모든 시험 종목의 풀이·북마크·복습 큐·보기 설정을 지웁니다.</span>
            </button>
          </div>
          <div class="study-reset-foot">
            <button type="button" class="study-reset-cancel" data-action="reset-cancel">취소</button>
          </div>
        </div>
        <p class="study-reset-status" id="studyResetStatus" role="status" aria-live="polite" hidden></p>
      </div>
    </section>

    <div class="study-layout">
      <!-- 학습 탐색: PC 좌측 고정 레일 / 모바일 바텀 시트 -->
      <aside class="study-rail" id="studyRail" aria-label="학습 탐색">
        <div class="study-rail-head">
          <strong>학습 탐색</strong>
          <button type="button" class="study-rail-close" id="studyRailClose" aria-label="학습 탐색 닫기">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg>
          </button>
        </div>

        <div class="study-rail-section">
          <p class="study-rail-label">시험 종목<span class="study-rail-badge" id="activeExamBadge">개인정보관리사 (CPPG)</span></p>
          <div class="category-bar" id="categoryBar">
            <button class="cat-chip active" data-cat="cppg">개인정보관리사 (CPPG)</button>
            <button class="cat-chip" data-cat="infosec_written">정보보안기사 (필기)</button>
            <button class="cat-chip" data-cat="infosec_practical">정보보안기사 (실기)</button>
            <button class="cat-chip" data-cat="ismsp_auditor">ISMS-P 인증심사원</button>
            <button class="cat-chip" data-cat="custom">맞춤 분석 (파일·URL)</button>
            <button class="cat-chip add-chip" id="btnAddResource" data-cat="add_new">+ 새 자료 등록</button>
          </div>
        </div>

        <div class="study-rail-section" id="railModeSection">
          <p class="study-rail-label">모드</p>
          <div class="mode-nav-grid" id="modeNavGrid">
            <button class="mode-btn active" data-mode="quiz" id="modeQuizBtn">
              <span class="btn-text-full" id="modeQuizLabel">실전 모의고사 5회 + AI 특강 (430제)</span>
              <span class="btn-text-mobile" id="modeQuizLabelMobile">실전 430제</span>
            </button>
            <button class="mode-btn" data-mode="summary" id="modeSummaryBtn">
              <span class="btn-text-full" id="modeSummaryLabel">전 과목 핵심 요약노트</span>
              <span class="btn-text-mobile" id="modeSummaryLabelMobile">핵심 요약집</span>
            </button>
            <button class="mode-btn" data-mode="custom" id="modeCustomBtn">
              <span class="btn-text-full" id="modeCustomLabel">맞춤 AI 분석 &amp; 퀴즈</span>
              <span class="btn-text-mobile" id="modeCustomLabelMobile">맞춤 AI</span>
            </button>
            <button class="mode-btn" data-mode="review" id="modeReviewBtn" title="오답·북마크 복습 큐">
              <span class="btn-text-full" id="modeReviewLabel">오답·북마크 복습 큐</span>
              <span class="btn-text-mobile" id="modeReviewLabelMobile">복습</span>
              <span class="mode-count is-zero" id="modeReviewCount">0</span>
            </button>
          </div>
        </div>

        <div class="study-rail-section" id="railExamSection">
          <p class="study-rail-label">회차</p>
          <div class="exam-btn-group" id="examBtnGroup">
            <!-- Rendered dynamically -->
          </div>
        </div>

        <div class="study-rail-section" id="railSubjSection">
          <p class="study-rail-label">과목</p>
          <div class="subj-chips-scroll" id="subjPills">
            <!-- Rendered dynamically -->
          </div>
        </div>

        <div class="study-rail-section" id="railToolsSection">
          <p class="study-rail-label">보기</p>
          <div class="tools-wrap">
            <button class="tool-btn" id="btnWrongOnly">오답만 보기</button>
            <button class="tool-btn" id="btnBookmarkOnly">북마크만</button>
          </div>
        </div>

        <button type="button" class="study-apply-btn" id="studyApplyBtn">결과 보기 <span id="studyApplyCount"></span></button>
      </aside>

      <section class="study-main">
        <div class="study-mobile-bar">
          <button type="button" class="study-filter-btn" id="studyFilterOpenBtn" aria-expanded="false" aria-controls="studyRail">
            탐색<span class="study-filter-badge is-zero" id="studyFilterBadge">0</span>
          </button>
          <div class="study-mobile-mode" id="mobileModeSlot"></div>
        </div>
        <div class="study-mobile-subj" id="mobileSubjSlot"></div>

    <!-- Add Resource Panel -->
    <div class="add-resource-panel" id="addResourcePanel">
      <div class="panel-header">
        <div class="panel-title">
          <span>새 학습자료 분석 &amp; 카테고리 등록</span>
        </div>
        <button class="panel-close" id="btnCloseAddPanel" title="닫기">&times;</button>
      </div>
      <div class="panel-form">
        <div class="form-group">
          <label class="form-label">시험명 또는 카테고리 제목</label>
          <input type="text" class="form-input" id="newCategoryTitle" placeholder="예: 개인정보보호법 2026 개정특강, AWS SAA, 네트워크관리사">
        </div>
        
        <div class="form-group">
          <label class="form-label">학습 자료 유형</label>
          <div class="source-type-selector">
            <button type="button" class="source-type-btn active" id="btnSourceFile" data-action="source-type" data-type="file">문서 파일 (PDF / TXT / MD)</button>
            <button type="button" class="source-type-btn" id="btnSourceUrl" data-action="source-type" data-type="url">웹 링크 (URL)</button>
          </div>
        </div>

        <div class="form-group" id="fileInputGroup">
          <label class="form-label">문서 파일 첨부</label>
          <input type="file" id="studyFileInput" accept=".pdf,.txt,.md,.json" style="display:none;" data-action="file-select">
          <div class="drop-zone" id="dropZone" data-action="pick-file">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-bottom:8px;color:var(--text-muted);"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="17 8 12 3 7 8"></polyline><line x1="12" y1="3" x2="12" y2="15"></line></svg>
            <div class="drop-text" id="dropFileName">클릭하여 PDF, TXT, MD 파일 선택 또는 드래그 앤 드롭</div>
            <div class="drop-hint">CPPG 요약본, 기출 해설서, 기술 표준 문서를 지원합니다</div>
          </div>
        </div>

        <div class="form-group" id="urlInputGroup" style="display:none;">
          <label class="form-label">웹 페이지 URL 링크</label>
          <input type="url" class="form-input" id="studyUrlInput" placeholder="https://law.go.kr/... 또는 기술 공식 문서 링크">
        </div>

        <div class="form-group">
          <label class="form-label">엑사원 AI 분석 옵션</label>
          <div class="panel-options">
            <label class="option-check"><input type="checkbox" id="chkSummary" checked> 핵심 3줄 서머리 &amp; 중요 개념 추출</label>
            <label class="option-check"><input type="checkbox" id="chkQuiz" checked> 실전 5지선다 문제 세트 자동 출제</label>
            <label class="option-check"><input type="checkbox" id="chkTraps" checked> 시험 빈출 함정 포인트 정리</label>
          </div>
        </div>

        <button type="button" class="submit-btn" id="btnRequestAnalysis" data-action="request-analysis">
          <span>AI 분석 &amp; 카테고리 퀴즈 생성</span>
        </button>
      </div>
    </div>

    <!-- QUIZ TOOLBAR: 보기 방식 · 문제 섞기 -->
    <div class="quiz-toolbar" id="quizToolbar" aria-label="풀이 도구">
      <div class="view-switch" role="group" aria-label="보기 방식">
        <button type="button" class="view-btn active" id="viewAllBtn" data-action="view-mode" data-view="all" aria-pressed="true">전체 보기</button>
        <button type="button" class="view-btn" id="viewFocusBtn" data-action="view-mode" data-view="focus" aria-pressed="false">한 문제씩</button>
      </div>
      <span class="toolbar-spacer"></span>
      <button type="button" class="tool-btn" id="btnShuffle" data-action="shuffle-toggle" aria-pressed="false">문제 섞기</button>
      <button type="button" class="tool-btn" id="btnReshuffle" data-action="shuffle-again">다시 섞기</button>
    </div>

    <div class="focus-nav" id="focusNavTop" hidden>
      <button type="button" class="focus-btn" id="focusPrevBtn" data-action="focus-prev">이전</button>
      <span class="focus-progress" id="focusProgressTop">1 / 1</span>
      <button type="button" class="focus-btn" id="focusNextBtn" data-action="focus-next">다음</button>
    </div>

    <!-- QUIZ VIEW -->
    <div class="questions-list" id="questionsList">
      <!-- Questions rendered dynamically -->
    </div>

    <div class="focus-nav focus-nav-below" id="focusNavBottom" hidden>
      <button type="button" class="focus-btn" id="focusPrevBtnBottom" data-action="focus-prev">이전</button>
      <span class="focus-progress" id="focusProgressBottom">1 / 1</span>
      <button type="button" class="focus-btn" id="focusNextBtnBottom" data-action="focus-next">다음</button>
    </div>

    <!-- REVIEW QUEUE VIEW -->
    <section class="review-section" id="reviewSection" aria-label="오답·북마크 복습 큐">
      <div class="review-hero">
        <div>
          <span class="hero-pill">간격 반복 복습</span>
          <h2 class="review-hero-title">오늘 복습할 문항 <strong id="reviewDueTitle">0</strong>개</h2>
          <p class="review-hero-desc">틀린 문제와 북마크한 문제가 자동으로 쌓입니다. 정답을 맞히면 1일 → 3일 → 7일 → 14일 → 30일로 간격이 늘고, 틀리면 같은 날 다시 나옵니다.</p>
        </div>
        <div class="review-metrics">
          <div class="review-metric"><span>오늘 복습</span><strong id="reviewDueCount">0</strong></div>
          <div class="review-metric"><span>전체 큐</span><strong id="reviewTotalCount">0</strong></div>
          <div class="review-metric"><span>예정</span><strong id="reviewPlannedCount">0</strong></div>
        </div>
        <div class="review-tabs" role="tablist" aria-label="복습 범위">
          <button type="button" class="review-tab active" id="reviewDueTab" role="tab" aria-selected="true" data-action="review-tab" data-tab="due">오늘 복습<span class="review-tab-count" id="reviewDueTabCount">0</span></button>
          <button type="button" class="review-tab" id="reviewAllTab" role="tab" aria-selected="false" data-action="review-tab" data-tab="all">전체 복습 큐<span class="review-tab-count" id="reviewAllTabCount">0</span></button>
        </div>
      </div>
      <div class="questions-list" id="reviewList"></div>
      <div class="review-empty" id="reviewEmpty" hidden></div>
    </section>

    <!-- SUMMARY VIEW -->
    <div class="summary-section" id="summarySection">
      <!-- Dynamic summary cards loaded here -->
    </div>

    <!-- CUSTOM AI ANALYSIS VIEW -->
    <div class="custom-section" id="customSection">
      <div class="custom-hero-banner">
        <div class="custom-hero-title">
          <span>LG 엑사원(EXAONE) 심층 분석 &amp; 맞춤 출제</span>
        </div>
        <div class="custom-hero-desc">
          수험서 핵심 단원과 법령·기술 문서를 엑사원 모델(k-exaone_v2.5)이 분석하여 핵심 요약, 시험 빈출 함정 포인트, 그리고 법적 근거가 완비된 실전 5지선다 문제를 맞춤 생성했습니다.
        </div>
      </div>

      <div class="custom-guide-card">
        <div class="custom-guide-icon">안내</div>
        <div>
          <div class="custom-guide-title">새로운 시험 파일이나 웹 URL을 분석하고 싶으신가요?</div>
          <div class="custom-guide-text">
            학습 탐색의 <strong>[+ 새 자료 등록]</strong>을 누르시거나 피클 채팅창에 PDF 수험서, 웹 링크를 전달해 주시면 즉시 엑사원 AI가 이 화면에 새로운 시험 카테고리로 퀴즈를 탑재해 드립니다.
          </div>
        </div>
      </div>

      <div id="customUnitsList"></div>
    </div>

    <!-- CPPG 암호화 잠금: 비밀번호를 넣기 전에는 문항·요약을 아예 그리지 않는다 -->
    <section class="cppg-lock" id="cppgLock" hidden aria-labelledby="cppgLockTitle">
      <div class="cppg-lock-card">
        <div class="cppg-lock-icon" aria-hidden="true">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4.5" y="10.5" width="15" height="9.5" rx="2.2"></rect><path d="M8 10.5V7.8a4 4 0 0 1 8 0v2.7"></path><circle cx="12" cy="15.2" r="1.3"></circle><path d="M12 16.5v1.4"></path></svg>
        </div>
        <h2 class="cppg-lock-title" id="cppgLockTitle">CPPG 모의고사는 잠겨 있습니다</h2>
        <p class="cppg-lock-desc">개인정보관리사(CPPG) 실전 모의고사 430제와 핵심 요약집 125선은 AES-256-GCM으로 암호화되어 저장되어 있습니다. 비밀번호를 입력하면 이 브라우저 탭에서 바로 열립니다.</p>
        <form class="cppg-lock-form" id="cppgLockForm" novalidate>
          <label class="cppg-lock-label" for="cppgLockInput">열람 비밀번호</label>
          <div class="cppg-lock-row">
            <input class="cppg-lock-input" id="cppgLockInput" name="cppg-password" type="password" autocomplete="current-password" spellcheck="false" autocapitalize="off" placeholder="비밀번호 입력" aria-describedby="cppgLockStatus" />
            <button class="cppg-lock-btn" id="cppgLockBtn" type="submit">열기</button>
          </div>
          <p class="cppg-lock-status" id="cppgLockStatus" role="status" aria-live="polite"></p>
        </form>
        <p class="cppg-lock-foot">입력한 비밀번호는 서버로 전송되지 않고, 암호 해제는 이 브라우저 안에서만 이루어집니다. 같은 탭을 쓰는 동안에는 다시 입력하지 않아도 되고, 탭을 닫으면 비밀번호는 지워집니다. 정보보안기사(필기·실기)·ISMS-P 탭은 비밀번호 없이 그대로 열립니다.</p>
      </div>
    </section>

      </section>
    </div>

    <div class="study-backdrop" id="studyBackdrop" hidden></div>

    <!-- 제휴 카드: 직접 작성한 학습 자료 하단 1곳 (monetization_config.json 의 url 이 있을 때만 그려진다) -->
    __STUDY_AFFILIATE__

    <!-- Footer -->
    <footer>
      <p>Infosec Archive · 자격증 &amp; 시험 공부 허브</p>
      <p>개인정보관리사(CPPG) · 정보보안기사(필기/실기) · ISMS-P 인증심사원 · 엑사원 AI 맞춤 분석</p>
    </footer>

  </div>

  <script src="cppg_questions.enc.js"></script>
  <script src="infosec_exam_data.js"></script>
  <script src="custom_study.js"></script>
  <script>
    // Theme Engine (index.html과 100% 동일한 secjobs-theme 동기화)
    const themeToggle = document.getElementById('themeToggle');
    const moonIcon = document.getElementById('moonIcon');
    const sunIcon = document.getElementById('sunIcon');

    function initTheme() {
      const saved = localStorage.getItem('secjobs-theme');
      if (saved === 'dark' || (!saved && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
        setTheme('dark');
      } else {
        setTheme('light');
      }
    }

    function setTheme(theme) {
      if (theme === 'dark') {
        document.documentElement.setAttribute('data-theme', 'dark');
        if (moonIcon) moonIcon.style.display = 'none';
        if (sunIcon) sunIcon.style.display = 'block';
        localStorage.setItem('secjobs-theme', 'dark');
      } else {
        document.documentElement.removeAttribute('data-theme');
        if (moonIcon) moonIcon.style.display = 'block';
        if (sunIcon) sunIcon.style.display = 'none';
        localStorage.setItem('secjobs-theme', 'light');
      }
    }

    if (themeToggle) {
      themeToggle.addEventListener('click', () => {
        const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
        setTheme(isDark ? 'light' : 'dark');
      });
    }
    initTheme();

    // Data Normalization Helper
    function normalizeQuestion(q) {
      if (!q) return null;
      return {
        id: q.id,
        exam: typeof q.exam === 'number' ? q.exam : 1,
        exam_name: q.exam_name || (q.exam ? `${q.exam}회 모의고사` : '모의고사'),
        subject_id: typeof q.subject_id === 'number' ? q.subject_id : 1,
        subject_name: q.subject || q.subject_name || '',
        question: q.prompt || q.question || '',
        options: q.choices || q.options || [],
        answer: typeof q.answer === 'number' ? q.answer : 1,
        explanation: q.explanation || ''
      };
    }

    // Global State
    let currentCategory = 'cppg'; // cppg | infosec_written | infosec_practical | ismsp_auditor | custom
    let currentMode = 'quiz'; // quiz | summary | custom
    let currentExam = 1;
    let currentSubj = 0;
    let wrongOnly = false;
    let bookmarksOnly = false;
    let bookmarks = {};
    let userAnswers = {};

    // 한 문제씩 보기 · 문제 섞기 상태
    let focusMode = false;
    let focusId = null;
    let focusIndex = 0;
    let shuffleOn = false;
    let shuffleOrder = {};   // scopeKey -> 섞은 문항 id 배열
    const VIEW_MODE_KEY = 'study_view_mode_v1';

    try {
      const saved = localStorage.getItem('study_user_answers_v4');
      if (saved) userAnswers = JSON.parse(saved);
    } catch(e) {}

    try {
      const savedMarks = localStorage.getItem('study_bookmarks_v1');
      if (savedMarks) bookmarks = JSON.parse(savedMarks) || {};
    } catch(e) {}

    try {
      if (localStorage.getItem(VIEW_MODE_KEY) === 'focus') focusMode = true;
    } catch(e) {}

    function saveBookmarks() {
      try {
        localStorage.setItem('study_bookmarks_v1', JSON.stringify(bookmarks));
      } catch(e) {}
    }

    function saveUserAnswers() {
      try {
        localStorage.setItem('study_user_answers_v4', JSON.stringify(userAnswers));
      } catch(e) {}
    }

    // Category Definitions
    const CATEGORIES = {
      cppg: {
        title: "개인정보관리사 (CPPG)",
        mainTitle: "CPPG 실전 모의고사 5회 430제 · 핵심 요약집 125선",
        mainDesc: "실전 모의고사 1~5회 400문항 + AI 개인정보보호 특강 30문항 즉시 채점, 문제 섞기·한 문제씩 풀기, 5과목 핵심정리 35선 + 공식 가이드라인 15선 + AI 특강 12선 + 용어·조문 사전 63선 검색 및 파일/URL AI 맞춤 분석",
        quizLabel: "실전 모의고사 5회 + AI 특강 (430제)",
        quizLabelShort: "실전 430제",
        exams: [
          { id: 1, full: "1회 실전 모의고사 (100문항)", short: "1회 (100제)" },
          { id: 2, full: "2회 실전 모의고사 (100문항)", short: "2회 (100제)" },
          { id: 3, full: "3회 실전 모의고사 (100문항)", short: "3회 (100제)" },
          { id: 4, full: "4회 AI 개인정보보호 특강 (30문항)", short: "AI 특강 (30제)" },
          { id: 5, full: "5회 실전 모의고사 (100문항)", short: "5회 (100제)" },
          { id: 0, full: "전체 430제 집중 풀이", short: "전체 430제" }
        ],
        subjects: [
          { id: 0, name: "전체" },
          { id: 1, name: "1과목: 이해" },
          { id: 2, name: "2과목: 제도" },
          { id: 3, name: "3과목: 라이프사이클" },
          { id: 4, name: "4과목: 보호조치" },
          { id: 5, name: "5과목: 관리체계" }
        ]
      },
      infosec_written: {
        title: "정보보안기사 (필기)",
        mainTitle: "2026 이기적 정보보안기사 필기 200제 & 내용별 심층요약·용어사전 158선",
        mainDesc: "2026 이기적 정보보안기사 필기+실기 올인원 편제 기준 1~4회 모의고사(각 50제) 총 200문항 및 내용별 심층 요약 50선 + 필수 핵심 용어사전 108선",
        quizLabel: "필기 모의고사 (200제)",
        quizLabelShort: "필기 200제",
        exams: [
          { id: 1, full: "1회 필기 실전 모의고사 (50문항)", short: "1회 (50제)" },
          { id: 2, full: "2회 필기 고난도 기출 (50문항)", short: "2회 (50제)" },
          { id: 3, full: "3회 필기 최신 기출 (50문항)", short: "3회 (50제)" },
          { id: 4, full: "4회 필기 심화 모의고사 (50문항)", short: "4회 (50제)" },
          { id: 0, full: "전체 200제 필기 집중 풀이", short: "전체 200제" }
        ],
        subjects: [
          { id: 0, name: "전체" },
          { id: 1, name: "1과목: 시스템" },
          { id: 2, name: "2과목: 네트워크" },
          { id: 3, name: "3과목: 애플리케이션" },
          { id: 4, name: "4과목: 정보보안 일반" },
          { id: 5, name: "5과목: 보안관리/법규" }
        ]
      },
      infosec_practical: {
        title: "정보보안기사 (실기)",
        mainTitle: "2026 이기적 정보보안기사 실기 100제 & 단답형 족보·실무 가이드 95선",
        mainDesc: "2026 이기적 올인원 실기 편제 기준 1~4회(단답 50제 + 서술실무 50제) 총 100문항 및 실기 내용별 심층 요약 35선 + 단답형 족보 60선",
        quizLabel: "실기 실전 문제 (100제)",
        quizLabelShort: "실기 100제",
        exams: [
          { id: 1, full: "1회 단답형 핵심 족보 (25문항)", short: "1회 단답 (25제)" },
          { id: 2, full: "2회 서술·실무형 분석 (25문항)", short: "2회 서술 (25제)" },
          { id: 3, full: "3회 최신 단답형 족보 (25문항)", short: "3회 단답 (25제)" },
          { id: 4, full: "4회 침해사고 분석·서술 (25문항)", short: "4회 서술 (25제)" },
          { id: 0, full: "전체 100제 실기 집중 풀이", short: "전체 100제" }
        ],
        subjects: [
          { id: 0, name: "전체" },
          { id: 1, name: "1영역: 단답형" },
          { id: 2, name: "2영역: 시스템/네트워크" },
          { id: 3, name: "3영역: 시큐어코딩" },
          { id: 4, name: "4영역: 서술형/관리" }
        ]
      },
      ismsp_auditor: {
        title: "ISMS-P 인증심사원",
        mainTitle: "ISMS-P 인증심사원 실전 결함판정 퀴즈 (30제) & 인증기준 심층 요약 25선",
        mainDesc: "1영역 관리체계(16개) · 2영역 보호대책(64개) · 3영역 개인정보(22개) 실전 결함판정 시나리오 퀴즈 1·2회(총 30문항) 및 인증기준별 요구사항·결함 판정 포인트 25선",
        quizLabel: "실전 결함 퀴즈 (30제)",
        quizLabelShort: "결함 30제",
        exams: [
          { id: 1, full: "1회 실전 결함판정 모의고사 (15문항)", short: "1회 (15제)" },
          { id: 2, full: "2회 고난도 결함판정 모의고사 (15문항)", short: "2회 (15제)" },
          { id: 0, full: "전체 30제 결함판정 집중 풀이", short: "전체 30제" }
        ],
        subjects: [
          { id: 0, name: "전체" },
          { id: 1, name: "1영역: 관리체계" },
          { id: 2, name: "2영역: 보호대책" },
          { id: 3, name: "3영역: 개인정보" }
        ]
      },
      custom: {
        title: "맞춤 분석 (파일·URL)",
        mainTitle: "파일·웹 URL AI 맞춤 분석 & 출제 세트",
        mainDesc: "LG 엑사원(EXAONE) AI로 분석한 핵심 요약 및 맞춤형 5지선다 실전 퀴즈",
        quizLabel: "맞춤 퀴즈 풀기",
        quizLabelShort: "맞춤 퀴즈",
        exams: [
          { id: 1, full: "엑사원 맞춤 분석 퀴즈", short: "맞춤 퀴즈" },
          { id: 0, full: "전체 맞춤 문제 풀이", short: "전체 풀이" }
        ],
        subjects: [
          { id: 0, name: "전체" }
        ]
      }
    };

    // DOM Elements
    const pageMainTitle = document.getElementById('pageMainTitle');
    const pageMainDesc = document.getElementById('pageMainDesc');
    const activeExamBadge = document.getElementById('activeExamBadge');
    const categoryBar = document.getElementById('categoryBar');
    const addResourcePanel = document.getElementById('addResourcePanel');
    const btnAddResource = document.getElementById('btnAddResource');
    const btnCloseAddPanel = document.getElementById('btnCloseAddPanel');

    const modeNavGrid = document.getElementById('modeNavGrid');
    const modeQuizBtn = document.getElementById('modeQuizBtn');
    const modeSummaryBtn = document.getElementById('modeSummaryBtn');
    const modeCustomBtn = document.getElementById('modeCustomBtn');
    const modeQuizLabel = document.getElementById('modeQuizLabel');
    const modeQuizLabelMobile = document.getElementById('modeQuizLabelMobile');

    const examBtnGroup = document.getElementById('examBtnGroup');
    const subjPills = document.getElementById('subjPills');
    const questionsList = document.getElementById('questionsList');
    const summarySection = document.getElementById('summarySection');
    const customSection = document.getElementById('customSection');
    const reviewSection = document.getElementById('reviewSection');

    // ---- CPPG 암호화 잠금 (AES-256-GCM · 브라우저 WebCrypto 로만 복호화) ----
    const cppgLock = document.getElementById('cppgLock');
    const cppgLockForm = document.getElementById('cppgLockForm');
    const cppgLockInput = document.getElementById('cppgLockInput');
    const cppgLockBtn = document.getElementById('cppgLockBtn');
    const cppgLockStatus = document.getElementById('cppgLockStatus');
    const CPPG_SESSION_KEY = 'study_cppg_pass_v1';
    const CPPG_AAD = 'infosec-archive/cppg/v1';

    function cppgDataReady() {
      return !!(window.ALL_QUESTIONS && window.ALL_QUESTIONS.length);
    }

    function setCppgLockStatus(text, isError) {
      if (!cppgLockStatus) return;
      cppgLockStatus.textContent = text || '';
      cppgLockStatus.classList.toggle('is-error', !!isError);
      if (cppgLockInput) cppgLockInput.setAttribute('aria-invalid', isError ? 'true' : 'false');
    }

    function bytesFromBase64(b64) {
      const bin = window.atob(b64);
      const out = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
      return out;
    }

    async function decryptCppgData(password) {
      const enc = window.CPPG_ENC;
      if (!enc || !enc.ct) throw new Error('no-data');
      if (!(window.crypto && window.crypto.subtle)) throw new Error('no-crypto');
      const subtle = window.crypto.subtle;
      let key;
      try {
        const baseKey = await subtle.importKey('raw', new TextEncoder().encode(password), 'PBKDF2', false, ['deriveKey']);
        key = await subtle.deriveKey(
          { name: 'PBKDF2', salt: bytesFromBase64(enc.salt), iterations: Number(enc.iter) || 600000, hash: 'SHA-256' },
          baseKey, { name: 'AES-GCM', length: 256 }, false, ['decrypt']
        );
      } catch (e) {
        throw new Error('no-crypto');
      }
      let plain;
      try {
        plain = await subtle.decrypt(
          { name: 'AES-GCM', iv: bytesFromBase64(enc.iv), additionalData: new TextEncoder().encode(CPPG_AAD), tagLength: 128 },
          key, bytesFromBase64(enc.ct)
        );
      } catch (e) {
        throw new Error('bad-password');
      }
      const payload = JSON.parse(new TextDecoder().decode(plain));
      window.ALL_QUESTIONS = payload.questions || [];
      window.CPPG_SUMMARY_DATA = payload.summaries || {};
      reviewQuestionIndex = null;
      return window.ALL_QUESTIONS.length;
    }

    function showCppgLock() {
      if (!cppgLock) return;
      cppgLock.hidden = false;
      questionsList.style.display = 'none';
      summarySection.style.display = 'none';
      customSection.style.display = 'none';
      reviewSection.style.display = 'none';
      const quizToolbar = document.getElementById('quizToolbar');
      if (quizToolbar) quizToolbar.hidden = true;
      ['focusNavTop', 'focusNavBottom'].forEach(function (id) {
        const el = document.getElementById(id);
        if (el) el.hidden = true;
      });
      const totalEl = document.getElementById('topTotal');
      if (totalEl) totalEl.textContent = '잠김';
      ['topSolved', 'topCorrect', 'topRate'].forEach(function (id) {
        const el = document.getElementById(id);
        if (el) el.textContent = '0';
      });
      const pctEl = document.getElementById('progressPct');
      if (pctEl) pctEl.textContent = '0%';
      const fillEl = document.getElementById('progressFill');
      if (fillEl) fillEl.style.width = '0%';
      syncRailVisibility();
      updateFilterBadge();
    }

    function hideCppgLock() {
      if (cppgLock) cppgLock.hidden = true;
    }

    async function tryUnlockCppg() {
      if (!cppgLockInput) return;
      const value = (cppgLockInput.value || '').trim();
      if (!value) {
        setCppgLockStatus('비밀번호를 입력해 주세요.', true);
        cppgLockInput.focus();
        return;
      }
      if (cppgLockBtn) { cppgLockBtn.disabled = true; cppgLockBtn.textContent = '여는 중'; }
      setCppgLockStatus('암호를 확인하고 있습니다.', false);
      try {
        await decryptCppgData(value);
        try { sessionStorage.setItem(CPPG_SESSION_KEY, value); } catch (e) {}
        cppgLockInput.value = '';
        setCppgLockStatus('', false);
        hideCppgLock();
        renderControls();
        updateStats();
        switchMode(currentMode);
        syncReviewQueue();
        updateReviewBadges();
        if (window.innerWidth >= 1024) {
          const focusTarget = document.querySelector('#questionsList .q-card');
          if (focusTarget) focusTarget.setAttribute('tabindex', '-1');
        }
      } catch (err) {
        const code = err && err.message;
        if (code === 'bad-password') setCppgLockStatus('비밀번호가 맞지 않습니다. 다시 확인해 주세요.', true);
        else if (code === 'no-crypto') setCppgLockStatus('이 브라우저에서는 암호를 풀 수 없습니다. 최신 브라우저에서 다시 시도해 주세요.', true);
        else setCppgLockStatus('학습 데이터를 열지 못했습니다. 잠시 후 다시 시도해 주세요.', true);
        cppgLockInput.focus();
        cppgLockInput.select();
      } finally {
        if (cppgLockBtn) { cppgLockBtn.disabled = false; cppgLockBtn.textContent = '열기'; }
      }
    }

    if (cppgLockForm) {
      cppgLockForm.addEventListener('submit', function (e) {
        e.preventDefault();
        tryUnlockCppg();
      });
    }

    // Add Resource Panel Toggle
    btnAddResource.addEventListener('click', (e) => {
      e.stopPropagation();
      addResourcePanel.classList.toggle('show');
      if (addResourcePanel.classList.contains('show')) {
        addResourcePanel.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }
    });
    btnCloseAddPanel.addEventListener('click', () => {
      addResourcePanel.classList.remove('show');
    });

    // Category Switching
    categoryBar.querySelectorAll('.cat-chip:not(.add-chip)').forEach(btn => {
      btn.addEventListener('click', () => {
        const cat = btn.getAttribute('data-cat');
        switchCategory(cat);
      });
    });

    function switchCategory(cat) {
      if (!CATEGORIES[cat]) return;
      currentCategory = cat;
      currentExam = 1;
      currentSubj = 0;

      // Update Active Category Chip
      categoryBar.querySelectorAll('.cat-chip:not(.add-chip)').forEach(b => {
        b.classList.toggle('active', b.getAttribute('data-cat') === cat);
      });

      const conf = CATEGORIES[cat];
      pageMainTitle.textContent = conf.mainTitle;
      pageMainDesc.textContent = conf.mainDesc;
      activeExamBadge.textContent = conf.title;

      // Update Mode Labels
      if (modeQuizLabel) modeQuizLabel.textContent = conf.quizLabel;
      if (modeQuizLabelMobile) modeQuizLabelMobile.textContent = conf.quizLabelShort;

      renderControls();
      updateStats();

      if (cat === 'custom') {
        switchMode('custom');
      } else {
        if (currentMode === 'custom') currentMode = 'quiz';
        switchMode(currentMode);
      }
      updateFilterBadge();
      maybeCloseStudyRail();
    }

    function renderControls() {
      const conf = CATEGORIES[currentCategory];
      
      // 1. Exam buttons
      examBtnGroup.innerHTML = '';
      conf.exams.forEach(ex => {
        const btn = document.createElement('button');
        btn.className = `exam-btn ${currentExam === ex.id ? 'active' : ''}`;
        btn.innerHTML = `<span class="btn-text-full">${ex.full}</span><span class="btn-text-mobile">${ex.short}</span>`;
        btn.addEventListener('click', () => {
          currentExam = ex.id;
          renderControls();
          updateStats();
          renderQuestions();
          updateFilterBadge();
          maybeCloseStudyRail();
        });
        examBtnGroup.appendChild(btn);
      });

      // 2. Subject Pills
      subjPills.innerHTML = '';
      conf.subjects.forEach(sub => {
        const pill = document.createElement('button');
        pill.className = `filter-pill ${currentSubj === sub.id ? 'active' : ''}`;
        pill.textContent = sub.name;
        pill.addEventListener('click', () => {
          currentSubj = sub.id;
          renderControls();
          renderQuestions();
          updateFilterBadge();
          maybeCloseStudyRail();
        });
        subjPills.appendChild(pill);
      });
    }

    // Mode Switching
    modeNavGrid.querySelectorAll('.mode-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const mode = btn.getAttribute('data-mode');
        switchMode(mode);
      });
    });

    function switchMode(mode) {
      currentMode = mode;
      modeNavGrid.querySelectorAll('.mode-btn').forEach(b => {
        b.classList.toggle('active', b.getAttribute('data-mode') === mode);
      });

      // CPPG는 비밀번호로 복호화되기 전까지 문항·요약·복습 화면을 열지 않는다.
      if (currentCategory === 'cppg' && !cppgDataReady()) {
        showCppgLock();
        return;
      }
      // 다른 종목(정보보안기사·ISMS-P·맞춤)은 비밀번호 없이 바로 연다.
      if (cppgLock && !cppgLock.hidden) hideCppgLock();

      if (mode === 'quiz') {
        questionsList.style.display = 'flex';
        summarySection.style.display = 'none';
        customSection.style.display = 'none';
        reviewSection.style.display = 'none';
        renderQuestions();
      } else if (mode === 'summary') {
        questionsList.style.display = 'none';
        summarySection.style.display = 'flex';
        customSection.style.display = 'none';
        reviewSection.style.display = 'none';
        renderSummaries();
      } else if (mode === 'custom') {
        questionsList.style.display = 'none';
        summarySection.style.display = 'none';
        customSection.style.display = 'block';
        reviewSection.style.display = 'none';
        renderCustomUnits();
      } else if (mode === 'review') {
        questionsList.style.display = 'none';
        summarySection.style.display = 'none';
        customSection.style.display = 'none';
        reviewSection.style.display = 'flex';
        renderReview();
      }
      syncRailVisibility();
      const quizToolbar = document.getElementById('quizToolbar');
      if (quizToolbar) quizToolbar.hidden = mode !== 'quiz';
      if (mode !== 'quiz') {
        ['focusNavTop', 'focusNavBottom'].forEach(function (id) {
          const el = document.getElementById(id);
          if (el) el.hidden = true;
        });
      }
      updateFilterBadge();
    }

    // 요약·맞춤·복습 모드에서는 회차/과목/보기 선택이 쓰이지 않으므로 레일에서 감춘다.
    // (모바일에서는 회차·과목이 본문 상단/칩으로 옮겨가므로 드로어에서 감춘다.)
    let railMobileMount = false;

    function syncRailVisibility() {
      const quizMode = currentMode === 'quiz';
      const exam = document.getElementById('railExamSection');
      const subj = document.getElementById('railSubjSection');
      const tools = document.getElementById('railToolsSection');
      if (exam) exam.hidden = !quizMode;
      if (subj) subj.hidden = !quizMode || railMobileMount;
      if (tools) tools.hidden = !quizMode;
    }

    function getQuestionsForCategory(cat) {
      let raw = [];
      if (cat === 'cppg') {
        raw = window.ALL_QUESTIONS || [];
      } else if (cat === 'infosec_written') {
        raw = (window.INFOSEC_WRITTEN_DATA && window.INFOSEC_WRITTEN_DATA.questions) || [];
      } else if (cat === 'infosec_practical') {
        raw = (window.INFOSEC_PRACTICAL_DATA && window.INFOSEC_PRACTICAL_DATA.questions) || [];
      } else if (cat === 'ismsp_auditor') {
        raw = (window.ISMSP_AUDITOR_DATA && window.ISMSP_AUDITOR_DATA.questions) || [];
      } else if (cat === 'custom') {
        const customUnits = (window.CUSTOM_STUDY_DATA && window.CUSTOM_STUDY_DATA.units) || [];
        const flat = [];
        customUnits.forEach((u, uIdx) => {
          (u.practice_questions || []).forEach(q => {
            flat.push({
              id: q.id || `custom_${uIdx}_${q.q_index}`,
              exam: 1,
              exam_name: u.unit_title,
              subject_id: uIdx + 1,
              subject_name: u.unit_title,
              prompt: q.question,
              choices: q.options,
              answer: q.answer,
              explanation: q.explanation
            });
          });
        });
        raw = flat;
      }
      return raw.map(normalizeQuestion).filter(Boolean);
    }

    function getQuestionsForCurrentCategory() {
      return getQuestionsForCategory(currentCategory);
    }

    function getFilteredQuestions() {
      const all = getQuestionsForCurrentCategory();
      return all.filter(q => {
        const matchExam = currentExam === 0 || q.exam === currentExam;
        const matchSubj = currentSubj === 0 || q.subject_id === currentSubj;
        return matchExam && matchSubj;
      });
    }

    function updateStats() {
      const all = getQuestionsForCurrentCategory();
      const examQuestions = all.filter(q => currentExam === 0 || q.exam === currentExam);
      const totalCount = examQuestions.length;
      
      let solved = 0;
      let correct = 0;
      examQuestions.forEach(q => {
        if (userAnswers[q.id]) {
          solved++;
          if (userAnswers[q.id].isCorrect) correct++;
        }
      });

      const acc = solved > 0 ? Math.round((correct / solved) * 100) : 0;
      document.getElementById('topTotal').textContent = totalCount;
      document.getElementById('topSolved').textContent = solved;
      document.getElementById('topCorrect').textContent = correct;
      
      let rateText = acc + '%';
      if (totalCount >= 20 && solved >= 15) {
        rateText += acc >= 60 ? ' (합격권)' : ' (보강필요)';
      }
      document.getElementById('topRate').textContent = rateText;

      // 실시간 진행률 바(푼 문제 / 회차 문항)
      const pct = totalCount > 0 ? Math.round((solved / totalCount) * 100) : 0;
      const pctEl = document.getElementById('progressPct');
      if (pctEl) pctEl.textContent = pct + '%';
      const fillEl = document.getElementById('progressFill');
      if (fillEl) fillEl.style.width = pct + '%';
      const barEl = document.getElementById('progressBar');
      if (barEl) barEl.setAttribute('aria-valuenow', String(pct));

      // 진행 초기화 패널이 열려 있으면 지울 건수·범위 문구를 최신 상태로 다시 계산한다.
      const resetPanel = document.getElementById('studyResetPanel');
      if (resetPanel && !resetPanel.hidden) refreshStudyResetScope();
    }

    const circles = ['①', '②', '③', '④', '⑤'];

    // ---- 문제 섞기(Fisher-Yates) · 한 문제씩 풀기 ----
    function shuffleScopeKey() {
      return [currentCategory, currentExam, currentSubj].join('|');
    }

    function fisherYates(arr) {
      const a = arr.slice();
      for (let i = a.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        const t = a[i]; a[i] = a[j]; a[j] = t;
      }
      return a;
    }

    function applyShuffleOrder(list) {
      if (!shuffleOn) return list;
      const key = shuffleScopeKey();
      if (!shuffleOrder[key] || !shuffleOrder[key].length) {
        shuffleOrder[key] = fisherYates(list.map(function (q) { return q.id; }));
      }
      const pos = {};
      shuffleOrder[key].forEach(function (id, i) { pos[id] = i; });
      // 새로 필터에 들어온 문항은 뒤로 보내고, 섞은 순서는 유지한다.
      return list.slice().sort(function (x, y) {
        const px = pos.hasOwnProperty(x.id) ? pos[x.id] : Number.MAX_SAFE_INTEGER;
        const py = pos.hasOwnProperty(y.id) ? pos[y.id] : Number.MAX_SAFE_INTEGER;
        return px - py;
      });
    }

    function rebuildShuffleOrder(list) {
      shuffleOrder[shuffleScopeKey()] = fisherYates(list.map(function (q) { return q.id; }));
    }

    // 현재 필터(회차·과목·오답만·북마크만)를 적용한 뒤 섞기 순서까지 반영한 목록
    function collectQuizList() {
      let list = getFilteredQuestions();
      if (wrongOnly) list = list.filter(function (q) { return userAnswers[q.id] && !userAnswers[q.id].isCorrect; });
      if (bookmarksOnly) list = list.filter(function (q) { return !!bookmarks[q.id]; });
      return applyShuffleOrder(list);
    }

    function syncViewButtons() {
      const all = document.getElementById('viewAllBtn');
      const foc = document.getElementById('viewFocusBtn');
      if (all) { all.classList.toggle('active', !focusMode); all.setAttribute('aria-pressed', String(!focusMode)); }
      if (foc) { foc.classList.toggle('active', focusMode); foc.setAttribute('aria-pressed', String(focusMode)); }
    }

    function syncShuffleButton() {
      const btn = document.getElementById('btnShuffle');
      if (!btn) return;
      btn.classList.toggle('active', shuffleOn);
      btn.setAttribute('aria-pressed', String(shuffleOn));
      btn.textContent = shuffleOn ? '섞기 해제' : '문제 섞기';
      const again = document.getElementById('btnReshuffle');
      if (again) again.disabled = !shuffleOn;
    }

    function updateFocusNav(list) {
      const show = focusMode && currentMode === 'quiz' && list.length > 0;
      ['focusNavTop', 'focusNavBottom'].forEach(function (id) {
        const el = document.getElementById(id);
        if (el) el.hidden = !show;
      });
      if (!show) return;
      let idx = -1;
      for (let i = 0; i < list.length; i++) { if (list[i].id === focusId) { idx = i; break; } }
      if (idx < 0) idx = Math.min(Math.max(focusIndex, 0), list.length - 1);
      focusIndex = idx;
      focusId = list[idx].id;
      const text = (idx + 1) + ' / ' + list.length;
      ['focusProgressTop', 'focusProgressBottom'].forEach(function (id) {
        const el = document.getElementById(id);
        if (el) el.textContent = text;
      });
      document.querySelectorAll('[data-action="focus-prev"]').forEach(function (b) { b.disabled = idx <= 0; });
      document.querySelectorAll('[data-action="focus-next"]').forEach(function (b) { b.disabled = idx >= list.length - 1; });
    }

    window.setStudyViewMode = function (mode) {
      focusMode = (mode === 'focus');
      focusId = null;
      focusIndex = 0;
      try { localStorage.setItem(VIEW_MODE_KEY, focusMode ? 'focus' : 'all'); } catch(e) {}
      syncViewButtons();
      if (currentMode === 'quiz') renderQuestions();
    };

    window.toggleStudyShuffle = function () {
      shuffleOn = !shuffleOn;
      if (shuffleOn) rebuildShuffleOrder(collectQuizList());
      focusId = null;
      focusIndex = 0;
      syncShuffleButton();
      if (currentMode === 'quiz') renderQuestions();
      updateFilterBadge();
    };

    window.reshuffleStudyQuestions = function () {
      if (!shuffleOn) { return; }
      rebuildShuffleOrder(collectQuizList());
      focusId = null;
      focusIndex = 0;
      if (currentMode === 'quiz') renderQuestions();
    };

    window.moveStudyFocus = function (delta) {
      if (!focusMode) { focusMode = true; syncViewButtons(); }
      const list = collectQuizList();
      if (!list.length) { renderQuestions(); return; }
      let idx = -1;
      for (let i = 0; i < list.length; i++) { if (list[i].id === focusId) { idx = i; break; } }
      if (idx < 0) idx = Math.min(Math.max(focusIndex, 0), list.length - 1);
      const next = Math.min(list.length - 1, Math.max(0, idx + delta));
      focusIndex = next;
      focusId = list[next].id;
      renderQuestions();
      const card = document.querySelector('#questionsList .q-card');
      if (card && card.scrollIntoView) card.scrollIntoView({ block: 'start', behavior: 'smooth' });
    };

    function renderQuestions() {
      if (currentCategory === 'cppg' && !cppgDataReady()) {
        showCppgLock();
        return;
      }
      const list = collectQuizList();

      questionsList.innerHTML = '';
      if (list.length === 0) {
        questionsList.innerHTML = `
          <div style="text-align:center; padding: 48px 16px; color: var(--text-muted); background: var(--bg-surface); border: 1px solid var(--border-default); border-radius: 12px;">
            <div style="font-size:14px; font-weight:600;">조건에 해당하는 문제가 없습니다.</div>
            <div style="font-size:12px; margin-top:4px;">오답만 보기·북마크만 보기 필터나 과목 선택을 변경해 보세요.</div>
          </div>
        `;
        updateFocusNav([]);
        return;
      }

      let visible = list;
      if (focusMode) {
        let idx = -1;
        for (let i = 0; i < list.length; i++) { if (list[i].id === focusId) { idx = i; break; } }
        if (idx < 0) idx = Math.min(Math.max(focusIndex, 0), list.length - 1);
        focusIndex = idx;
        focusId = list[idx].id;
        visible = [list[idx]];
      }
      updateFocusNav(list);

      visible.forEach(function (q) {
        const idx = list.indexOf(q);
        const uAns = userAnswers[q.id];
        const card = document.createElement('div');
        card.className = 'q-card';

        let choicesHtml = '';
        (q.options || []).forEach((optText, cIdx) => {
          const choiceNum = cIdx + 1;
          let extraClass = '';
          if (uAns) {
            if (choiceNum === q.answer) {
              extraClass = 'correct';
            } else if (uAns.selected === choiceNum && !uAns.isCorrect) {
              extraClass = 'wrong';
            }
          }

          choicesHtml += `
            <div class="choice-row ${extraClass}" data-action="select-choice" data-id="${escapeHtml(q.id)}" data-choice="${choiceNum}">
              <div class="choice-circle">${circles[cIdx] || (cIdx+1)}</div>
              <div class="choice-text">${escapeHtml(optText)}</div>
            </div>
          `;
        });

        let expShowClass = uAns ? 'show' : '';
        let isCorrect = uAns && uAns.isCorrect;
        let expHeaderClass = isCorrect ? 'correct' : 'wrong';
        let expHeaderText = isCorrect ? '정답입니다' : '오답입니다';
        const marked = !!bookmarks[q.id];
        const inReview = !!reviewStore.items[q.id];

        card.innerHTML = `
          <div class="q-meta">
            <span class="q-badge">${escapeHtml(q.exam_name || '')}</span>
            <span class="q-badge">${escapeHtml(q.subject_name || '')}</span>
            <span class="q-num">Q${idx + 1}</span>
            <button type="button" class="q-mark q-review ${inReview ? 'is-on' : ''}" data-action="toggle-review" data-id="${escapeHtml(q.id)}" aria-pressed="${inReview ? 'true' : 'false'}">${inReview ? '복습 담김' : '복습 담기'}</button>
            <button type="button" class="q-mark ${marked ? 'is-on' : ''}" data-action="toggle-bookmark" data-id="${escapeHtml(q.id)}" aria-pressed="${marked ? 'true' : 'false'}">${marked ? '북마크됨' : '북마크'}</button>
          </div>
          <div class="q-prompt">${escapeHtml(q.question)}</div>
          <div class="choices-list">${choicesHtml}</div>
          <div class="exp-box ${expShowClass}" id="exp_${q.id}">
            <div class="exp-header ${expHeaderClass}">
              <span>정답: ${circles[q.answer - 1] || q.answer}</span>
              <span>${expHeaderText}</span>
            </div>
            <div>${escapeHtml(q.explanation)}</div>
          </div>
        `;

        questionsList.appendChild(card);
      });
    }

    window.handleSelectChoice = function(qid, choiceNum) {
      if (userAnswers[qid]) return; // 풀이 고정

      const all = getQuestionsForCurrentCategory();
      const q = all.find(item => item.id === qid);
      if (!q) return;

      const isCorrect = (choiceNum === q.answer);
      userAnswers[qid] = {
        selected: choiceNum,
        isCorrect: isCorrect,
        timestamp: Date.now()
      };
      saveUserAnswers();
      if (!isCorrect) {
        // 오답은 복습 큐로 이어진다(직접 뺀 문항도 다시 틀리면 되살린다).
        delete reviewStore.dismissed[qid];
      }
      syncReviewQueue();
      refreshReviewArea();
      updateStats();
      renderQuestions();
    };

    let summaryActiveFilter = 'all';
    let summarySearchQuery = '';

    window.setSummaryFilter = function(filterKey) {
      summaryActiveFilter = filterKey;
      const chips = document.querySelectorAll('.summary-chip-btn');
      chips.forEach(c => {
        if (c.getAttribute('data-filter') === filterKey) c.classList.add('active');
        else c.classList.remove('active');
      });
      renderSummaryCardsOnly();
    };

    window.handleSummarySearch = function(val) {
      summarySearchQuery = (val || '').trim().toLowerCase();
      renderSummaryCardsOnly();
    };

    // 요약 카드 개수는 하드코딩하지 않고 실제 데이터에서 계산한다(칩 카운트 = 데이터 100% 일치)
    function summaryCounts(catKey) {
      let d = null;
      if (catKey === 'cppg') d = window.CPPG_SUMMARY_DATA || {};
      else if (catKey === 'infosec_written') d = window.INFOSEC_WRITTEN_DATA || {};
      else if (catKey === 'infosec_practical') d = window.INFOSEC_PRACTICAL_DATA || {};
      const items = (d && d.summaries) || [];
      return {
        total: items.length,
        content: items.filter(s => s.type === 'content').length,
        term: items.filter(s => s.type === 'term').length,
        ai: items.filter(s => s.category === 'ai').length
      };
    }

    function buildSummaryChips(catKey) {
      const bar = document.getElementById('summaryChipsBar');
      if (!bar) return;
      const c = summaryCounts(catKey);
      const chips = [{ key: 'all', label: `전체 (${c.total})` }];
      if (catKey === 'cppg') {
        chips.push({ key: 'content', label: `내용별 핵심정리 (${c.content})` });
        chips.push({ key: 'term', label: `용어·조문 사전 (${c.term})` });
        chips.push({ key: 's1', label: '1과목: 이해' });
        chips.push({ key: 's2', label: '2과목: 제도' });
        chips.push({ key: 's3', label: '3과목: 라이프사이클' });
        chips.push({ key: 's4', label: '4과목: 보호조치' });
        chips.push({ key: 's5', label: '5과목: 관리체계' });
        chips.push({ key: 'ai', label: `AI 특강 (${c.ai})` });
      } else if (catKey === 'infosec_written') {
        chips.push({ key: 'content', label: `내용별 핵심정리 (${c.content})` });
        chips.push({ key: 'term', label: `필수 용어사전 (${c.term})` });
        chips.push({ key: 'system', label: '시스템 보안' });
        chips.push({ key: 'network', label: '네트워크 보안' });
        chips.push({ key: 'app', label: '애플리케이션 보안' });
        chips.push({ key: 'crypto', label: '암호학·일반' });
        chips.push({ key: 'law', label: '관리 및 법률' });
      } else {
        chips.push({ key: 'term', label: `단답형 족보 (${c.term})` });
        chips.push({ key: 'content', label: `내용별 핵심 (${c.content})` });
        chips.push({ key: 'system', label: '시스템 보안' });
        chips.push({ key: 'network', label: '네트워크 보안' });
        chips.push({ key: 'app', label: '애플리케이션 보안' });
        chips.push({ key: 'crypto', label: '암호학·인증' });
        chips.push({ key: 'law', label: '포렌식·법률' });
      }
      bar.innerHTML = chips.map(ch =>
        `<button class="summary-chip-btn${ch.key === 'all' ? ' active' : ''}" data-action="summary-filter" data-filter="${escapeHtml(ch.key)}">${escapeHtml(ch.label)}</button>`
      ).join('');
    }

    // ---- ISMS-P 인증기준 요약: 영역 필터 + 검색 ----
    let ismspSectionFilter = 'all';
    let ismspSearchQuery = '';

    window.setIsmspFilter = function(key) {
      ismspSectionFilter = key;
      document.querySelectorAll('#ismspChipsBar .summary-chip-btn').forEach(c => {
        if (c.getAttribute('data-filter') === key) c.classList.add('active');
        else c.classList.remove('active');
      });
      renderIsmspCards();
    };

    window.handleIsmspSearch = function(val) {
      ismspSearchQuery = (val || '').trim().toLowerCase();
      renderIsmspCards();
    };

    function buildIsmspChips() {
      const bar = document.getElementById('ismspChipsBar');
      if (!bar) return;
      const sums = (window.ISMSP_AUDITOR_DATA && window.ISMSP_AUDITOR_DATA.summaries) || [];
      const counts = sums.map(s => (s.topics || []).length);
      const total = counts.reduce((a, b) => a + b, 0);
      let html = `<button class="summary-chip-btn active" data-action="ismsp-filter" data-filter="all">전체 (${total})</button>`;
      sums.forEach((s, i) => {
        let area = (s.title || '').split('.')[0].trim();
        if (!area.endsWith('영역')) area += '영역';
        html += `<button class="summary-chip-btn" data-action="ismsp-filter" data-filter="sec${i}">${escapeHtml(area)} (${counts[i]})</button>`;
      });
      bar.innerHTML = html;
    }

    function renderIsmspCards() {
      const container = document.getElementById('ismspCardsContainer');
      if (!container) return;
      const sums = (window.ISMSP_AUDITOR_DATA && window.ISMSP_AUDITOR_DATA.summaries) || [];
      let shown = 0;
      container.innerHTML = '';
      sums.forEach((s, idx) => {
        if (ismspSectionFilter !== 'all' && ismspSectionFilter !== `sec${idx}`) return;
        let topicsHtml = '';
        (s.topics || []).forEach(t => {
          const text = (t.name || '') + ' ' + (t.points || []).join(' ');
          if (ismspSearchQuery && !text.toLowerCase().includes(ismspSearchQuery)) return;
          let pts = '';
          (t.points || []).forEach(p => { pts += `<li>${p}</li>`; });
          topicsHtml += `
            <div class="summary-topic">
              <div class="summary-topic-title">• ${escapeHtml(t.name)}</div>
              <ul>${pts}</ul>
            </div>
          `;
          shown++;
        });
        if (!topicsHtml) return;
        container.innerHTML += `
          <div class="summary-card">
            <div class="summary-header">
              <div class="summary-title">${escapeHtml(s.title)}</div>
              <div class="summary-badge">인증기준 요약</div>
            </div>
            ${topicsHtml}
          </div>
        `;
      });
      if (shown === 0) {
        container.innerHTML = `
          <div style="text-align:center; padding:48px 16px; color:var(--text-muted); font-size:13px;">
            일치하는 인증기준이 없습니다. 검색어를 변경해 보세요.
          </div>
        `;
      }
    }

    function renderSummaryCardsOnly() {
      const container = document.getElementById('summaryCardsContainer');
      if (!container) return;

      let rawItems = [];
      if (currentCategory === 'cppg') {
        const d = window.CPPG_SUMMARY_DATA || {};
        rawItems = d.summaries || [];
      } else if (currentCategory === 'infosec_written') {
        const d = window.INFOSEC_WRITTEN_DATA || {};
        rawItems = d.summaries || [];
      } else if (currentCategory === 'infosec_practical') {
        const d = window.INFOSEC_PRACTICAL_DATA || {};
        rawItems = d.summaries || [];
      } else if (currentCategory === 'ismsp_auditor') {
        rawItems = (window.ISMSP_AUDITOR_DATA && window.ISMSP_AUDITOR_DATA.summaries) || [];
      }

      // 모듈형 아이템 필터링
      const filtered = rawItems.filter(item => {
        // 필터 탭
        if (summaryActiveFilter !== 'all') {
          if (summaryActiveFilter === 'content' && item.type !== 'content') return false;
          if (summaryActiveFilter === 'term' && item.type !== 'term') return false;
          if (['system', 'network', 'app', 'crypto', 'law', 'ai'].includes(summaryActiveFilter)) {
            if (item.category !== summaryActiveFilter) return false;
          }
          if (/^s[1-5]$/.test(summaryActiveFilter)) {
            if (item.category !== summaryActiveFilter) return false;
          }
        }
        // 검색어 필터
        if (summarySearchQuery) {
          const title = (item.title || '').toLowerCase();
          const cat = (item.category_name || '').toLowerCase();
          const pts = (item.points || []).join(' ').toLowerCase();
          if (!title.includes(summarySearchQuery) && !cat.includes(summarySearchQuery) && !pts.includes(summarySearchQuery)) {
            return false;
          }
        }
        return true;
      });

      if (filtered.length === 0) {
        container.innerHTML = `
          <div style="text-align:center; padding:48px 16px; color:var(--text-muted); font-size:13px;">
            일치하는 용어나 요약 내용이 없습니다. 검색어를 변경해 보세요.
          </div>
        `;
        return;
      }

      container.innerHTML = '';
      filtered.forEach(s => {
        let ptsHtml = '';
        (s.points || []).forEach(p => {
          ptsHtml += `<li>${p}</li>`;
        });

        const badgeClass = (s.type === 'term') ? 'badge-term' : 'badge-content';
        const badgeLabel = s.badge || (s.type === 'term' ? '필수 용어사전' : '핵심 요약');
        const subtagHtml = s.category_name ? `<span class="summary-subtag">${escapeHtml(s.category_name)}</span>` : '';

        container.innerHTML += `
          <div class="summary-card">
            <div class="summary-header">
              <div class="summary-title">${escapeHtml(s.title)}${subtagHtml}</div>
              <div class="summary-badge ${badgeClass}">${escapeHtml(badgeLabel)}</div>
            </div>
            <div class="summary-topic">
              <ul>${ptsHtml}</ul>
            </div>
          </div>
        `;
      });
    }

    function renderSummaries() {
      summarySection.innerHTML = '';
      summaryActiveFilter = 'all';
      summarySearchQuery = '';

      if (currentCategory === 'cppg') {
        const cppgCounts = summaryCounts('cppg');
        summarySection.innerHTML = `
          <div class="summary-toolbar">
            <input type="text" id="summarySearchBox" class="summary-search-box"
                   placeholder="개념·조문·수치 검색 (예: 접속기록, 과징금, 가명정보, 72시간)..."
                   data-action="summary-search">
            <div class="summary-chips-scroll" id="summaryChipsBar"></div>
          </div>
          <div class="summary-section-note">5과목 전 범위 핵심정리 ${cppgCounts.content}선 + 용어·조문 사전 ${cppgCounts.term}선 · AI 특강 ${cppgCounts.ai}선 포함 · 총 ${cppgCounts.total}선</div>
          <div id="summaryCardsContainer" class="summary-section"></div>
        `;
        buildSummaryChips('cppg');
        renderSummaryCardsOnly();
      } else if (currentCategory === 'infosec_written') {
        summarySection.innerHTML = `
          <div class="summary-toolbar">
            <input type="text" id="summarySearchBox" class="summary-search-box"
                   placeholder="궁금한 용어나 개념 검색 (예: ASLR, PAM, IPSec, 유출통지)..."
                   data-action="summary-search">
            <div class="summary-chips-scroll" id="summaryChipsBar"></div>
          </div>
          <div id="summaryCardsContainer" class="summary-section"></div>
        `;
        buildSummaryChips('infosec_written');
        renderSummaryCardsOnly();
      } else if (currentCategory === 'infosec_practical') {
        summarySection.innerHTML = `
          <div class="summary-toolbar">
            <input type="text" id="summarySearchBox" class="summary-search-box"
                   placeholder="실기 명령어 또는 실무 가이드 검색 (예: find, umask, SQLi, Snort)..."
                   data-action="summary-search">
            <div class="summary-chips-scroll" id="summaryChipsBar"></div>
          </div>
          <div id="summaryCardsContainer" class="summary-section"></div>
        `;
        buildSummaryChips('infosec_practical');
        renderSummaryCardsOnly();
      } else if (currentCategory === 'ismsp_auditor') {
        summarySection.innerHTML = `
          <div class="summary-toolbar">
            <input type="text" id="ismspSearchBox" class="summary-search-box"
                   placeholder="인증기준 번호나 요구사항 검색 (예: 2.5.4, 위탁, 파기, 접속기록, 결함)..."
                   data-action="ismsp-search">
            <div class="summary-chips-scroll" id="ismspChipsBar"></div>
          </div>
          <div id="ismspCardsContainer" class="summary-section"></div>
        `;
        buildIsmspChips();
        renderIsmspCards();
      }
    }

    function renderCustomUnits() {
      const container = document.getElementById('customUnitsList');
      container.innerHTML = '';
      const data = window.CUSTOM_STUDY_DATA;
      if (!data || !data.units || data.units.length === 0) {
        container.innerHTML = `
          <div style="text-align:center; padding: 40px; color:var(--text-muted); background:var(--bg-surface); border:1px solid var(--border-default); border-radius:12px;">
            등록된 맞춤 분석 단원이 없습니다. 학습 탐색의 [+ 새 자료 등록]을 이용해 보세요.
          </div>
        `;
        return;
      }

      data.units.forEach(u => {
        let keyConceptsHtml = '';
        (u.key_concepts || []).forEach(c => {
          keyConceptsHtml += `
            <div style="margin-bottom:8px;">
              <strong style="color:var(--text-primary); font-size:13px;">${escapeHtml(c.term)}:</strong>
              <span style="color:var(--text-secondary); font-size:12.5px;">${escapeHtml(c.desc)}</span>
            </div>
          `;
        });

        let trapsHtml = '';
        (u.exam_traps || []).forEach(tr => {
          trapsHtml += `<li style="font-size:12.5px; color:var(--text-secondary); line-height:1.6; margin-bottom:4px;">• ${escapeHtml(tr)}</li>`;
        });

        container.innerHTML += `
          <div class="summary-card" style="margin-bottom:16px;">
            <div class="summary-header">
              <div class="summary-title">${escapeHtml(u.unit_title)}</div>
              <div class="summary-badge">엑사원 AI 분석</div>
            </div>
            <div style="background:var(--accent-subtle); border-left:3px solid var(--accent-primary); padding:10px 12px; border-radius:4px; font-size:12.5px; line-height:1.6; margin-bottom:14px; color:var(--text-primary);">
              <strong>핵심 요약:</strong> ${escapeHtml(u.ai_summary)}
            </div>
            <div class="summary-topic">
              <div class="summary-topic-title">• 중요 개념 정리</div>
              <div style="padding-left:4px;">${keyConceptsHtml}</div>
            </div>
            <div class="summary-topic">
              <div class="summary-topic-title">• 시험 빈출 함정 포인트</div>
              <ul style="list-style:none; padding-left:0;">${trapsHtml}</ul>
            </div>
          </div>
        `;
      });
    }

    // Tools
    const btnWrongOnly = document.getElementById('btnWrongOnly');
    btnWrongOnly.addEventListener('click', () => {
      wrongOnly = !wrongOnly;
      btnWrongOnly.classList.toggle('active', wrongOnly);
      btnWrongOnly.textContent = wrongOnly ? '전체 보기' : '오답만 보기';
      renderQuestions();
      updateFilterBadge();
    });

    // 오답노트 보조: 북마크한 문제만 모아 본다(기기 localStorage 보관).
    const btnBookmarkOnly = document.getElementById('btnBookmarkOnly');
    if (btnBookmarkOnly) {
      btnBookmarkOnly.addEventListener('click', () => {
        bookmarksOnly = !bookmarksOnly;
        btnBookmarkOnly.classList.toggle('active', bookmarksOnly);
        btnBookmarkOnly.textContent = bookmarksOnly ? '전체 보기' : '북마크만';
        renderQuestions();
        updateFilterBadge();
      });
    }

    window.toggleBookmark = function (qid) {
      if (!qid) return;
      if (bookmarks[qid]) delete bookmarks[qid];
      else {
        bookmarks[qid] = true;
        delete reviewStore.dismissed[qid];
      }
      saveBookmarks();
      syncReviewQueue();
      refreshReviewArea();
      renderQuestions();
      updateFilterBadge();
    };

    const btnReset = document.getElementById('btnReset');
    if (btnReset) {
      // 레일 '보기' 영역의 옛 초기화 버튼은 진행률 카드의 '진행 초기화'로 통합됐다(구버전 HTML 호환용).
      btnReset.addEventListener('click', () => { if (window.toggleStudyResetPanel) window.toggleStudyResetPanel(); });
    }

    // ---- 복습 큐(간격 반복): 오답·북마크에서 자동으로 시작한다 ----
    // 복습 결과·일정은 일반 퀴즈 기록(study_user_answers_v4)과 분리해 study_review_queue_v1 에만 저장한다.
    const REVIEW_STORAGE_KEY = 'study_review_queue_v1';
    const REVIEW_STEPS_DAYS = [1, 3, 7, 14, 30];
    const REVIEW_WRONG_DELAY_MS = 4 * 60 * 60 * 1000; // 틀리면 같은 날 다시
    const REVIEW_DAY_MS = 24 * 60 * 60 * 1000;
    let reviewStore = { version: 1, items: {}, dismissed: {} };
    let reviewTab = 'due';
    let reviewQuestionIndex = null;
    const reviewAnsweredNow = {}; // 이번 화면 세션에서 방금 푼 문항(결과·해설 유지)

    function loadReviewStore() {
      try {
        const raw = localStorage.getItem(REVIEW_STORAGE_KEY);
        const parsed = raw ? JSON.parse(raw) : null;
        if (parsed && typeof parsed === 'object') {
          reviewStore.items = (parsed.items && typeof parsed.items === 'object') ? parsed.items : {};
          reviewStore.dismissed = (parsed.dismissed && typeof parsed.dismissed === 'object') ? parsed.dismissed : {};
        }
      } catch (e) {
        reviewStore = { version: 1, items: {}, dismissed: {} };
      }
      Object.keys(reviewStore.items).forEach(id => {
        const item = reviewStore.items[id];
        if (!item || typeof item !== 'object') { delete reviewStore.items[id]; return; }
        item.stage = Number(item.stage) || 0;
        item.review_count = Number(item.review_count) || 0;
        item.correct_count = Number(item.correct_count) || 0;
        item.wrong_count = Number(item.wrong_count) || 0;
        item.added_at = Number(item.added_at) || Number(item.next_review_at) || Date.now();
        item.next_review_at = Number(item.next_review_at) || item.added_at;
        item.last_reviewed_at = Number(item.last_reviewed_at) || 0;
        item.manual = !!item.manual;
      });
    }

    function saveReviewStore() {
      try {
        localStorage.setItem(REVIEW_STORAGE_KEY, JSON.stringify(reviewStore));
      } catch (e) {}
    }

    // 모든 종목의 문항을 ID 하나로 찾을 수 있게 모아 둔다(복습 큐는 종목을 넘나든다).
    function getQuestionIndex() {
      if (reviewQuestionIndex) return reviewQuestionIndex;
      const index = {};
      ['cppg', 'infosec_written', 'infosec_practical', 'ismsp_auditor', 'custom'].forEach(cat => {
        getQuestionsForCategory(cat).forEach(q => {
          if (q && q.id != null && !index[q.id]) index[q.id] = q;
        });
      });
      reviewQuestionIndex = index;
      return index;
    }

    function reviewItemIsDue(item) {
      return !!item && item.next_review_at <= Date.now();
    }

    function reviewItemAnswerable(item) {
      return !!item && (!item.last_reviewed_at || item.next_review_at <= Date.now());
    }

    function addReviewItem(qid, manual) {
      if (!qid || reviewStore.items[qid]) return false;
      const now = Date.now();
      reviewStore.items[qid] = {
        stage: 0,
        next_review_at: now,
        review_count: 0,
        correct_count: 0,
        wrong_count: 0,
        last_result: null,
        last_selected: null,
        last_reviewed_at: 0,
        added_at: now,
        manual: !!manual
      };
      delete reviewStore.dismissed[qid];
      return true;
    }

    // 오답·북마크를 큐에 반영한다(같은 문항은 한 번만, 사용자가 뺀 문항은 다시 틀리기 전까지 되살리지 않는다).
    function syncReviewQueue() {
      const index = getQuestionIndex();
      const ids = Object.keys(index);
      if (!ids.length) return false;
      let changed = false;
      ids.forEach(qid => {
        const item = reviewStore.items[qid];
        const ans = userAnswers[qid];
        const auto = !!((ans && ans.isCorrect === false) || bookmarks[qid]);
        if (auto && !reviewStore.dismissed[qid]) {
          if (!item && addReviewItem(qid, false)) changed = true;
        } else if (!auto && item && !item.manual && !item.review_count) {
          delete reviewStore.items[qid];
          changed = true;
        }
      });
      // 데이터 재구성으로 사라진 문항은 큐에서 정리한다.
      // 단, CPPG가 잠겨 있어 문항을 아직 읽지 못한 때는 CPPG 복습 기록을 지우지 않는다.
      if (cppgDataReady()) {
        Object.keys(reviewStore.items).forEach(qid => {
          if (!index[qid]) { delete reviewStore.items[qid]; changed = true; }
        });
      }
      if (changed) saveReviewStore();
      return changed;
    }

    function reviewSummary() {
      const index = getQuestionIndex();
      const now = Date.now();
      const all = Object.keys(reviewStore.items)
        .filter(id => !!index[id])
        .sort((a, b) => reviewStore.items[a].next_review_at - reviewStore.items[b].next_review_at);
      const due = all.filter(id => reviewStore.items[id].next_review_at <= now);
      return { index: index, all: all, due: due, planned: all.length - due.length, now: now };
    }

    function formatReviewTime(ts) {
      const d = new Date(ts);
      const now = new Date();
      const dayStart = t => new Date(t.getFullYear(), t.getMonth(), t.getDate()).getTime();
      const days = Math.round((dayStart(d) - dayStart(now)) / REVIEW_DAY_MS);
      const hhmm = String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0');
      if (days <= 0) return '오늘 ' + hhmm;
      if (days === 1) return '내일 ' + hhmm;
      return (d.getMonth() + 1) + '월 ' + d.getDate() + '일 (' + days + '일 뒤)';
    }

    function setReviewText(id, value) {
      const el = document.getElementById(id);
      if (el) el.textContent = String(value);
    }

    function updateReviewBadges() {
      const s = reviewSummary();
      setReviewText('reviewDueCount', s.due.length);
      setReviewText('reviewTotalCount', s.all.length);
      setReviewText('reviewPlannedCount', s.planned);
      setReviewText('reviewDueTabCount', s.due.length);
      setReviewText('reviewAllTabCount', s.all.length);
      setReviewText('reviewDueTitle', s.due.length);
      const badge = document.getElementById('modeReviewCount');
      if (badge) {
        badge.textContent = String(s.due.length);
        badge.classList.toggle('is-zero', s.due.length === 0);
      }
    }

    function refreshReviewArea() {
      updateReviewBadges();
      if (currentMode === 'review') renderReview();
    }

    // ---- 학습 진행 초기화(2단계 인라인 확인) ----
    // 진행률 카드의 '진행 초기화' → 범위 선택(현재 회차만/시험공부 전체/취소).
    // 브라우저 confirm 창을 쓰지 않고, 같은 localStorage 키(study_user_answers_v4 · study_bookmarks_v1 ·
    // study_review_queue_v1 · study_view_mode_v1)를 그대로 유지해 '내 기록' 모달과 호환된다.
    const STUDY_RESET_KEYS = ['study_user_answers_v4', 'study_bookmarks_v1', 'study_review_queue_v1', 'study_view_mode_v1'];
    const STUDY_CATEGORY_IDS = ['cppg', 'infosec_written', 'infosec_practical', 'ismsp_auditor', 'custom'];

    // 회차 필터: exam 0(전체)이면 종목 전체, 아니면 그 회차 문항만.
    function scopeQuestionIds(questions, exam) {
      return (questions || []).filter(function (q) {
        return !!q && (exam === 0 || q.exam === exam);
      }).map(function (q) { return q.id; });
    }

    // 순수 초기화 로직: ids 에 속한 기록만 지운 새 상태를 돌려준다(wipeAll 이면 전부 초기화).
    function clearStudyRecords(state, ids, wipeAll) {
      const next = {
        userAnswers: wipeAll ? {} : Object.assign({}, (state && state.userAnswers) || {}),
        bookmarks: wipeAll ? {} : Object.assign({}, (state && state.bookmarks) || {}),
        items: wipeAll ? {} : Object.assign({}, (state && state.items) || {}),
        dismissed: wipeAll ? {} : Object.assign({}, (state && state.dismissed) || {})
      };
      if (!wipeAll) {
        (ids || []).forEach(function (id) {
          delete next.userAnswers[id];
          delete next.bookmarks[id];
          delete next.items[id];
          delete next.dismissed[id];
        });
      }
      return next;
    }

    function currentScopeIds() {
      return scopeQuestionIds(getQuestionsForCategory(currentCategory), currentExam);
    }

    function allScopeIds() {
      let ids = [];
      STUDY_CATEGORY_IDS.forEach(function (cat) {
        ids = ids.concat(scopeQuestionIds(getQuestionsForCategory(cat), 0));
      });
      return ids;
    }

    // id 목록 기준(또는 전체)으로 지울 기록 건수를 센다.
    function countStudyRecords(ids, limitToIds) {
      const inIds = {};
      (ids || []).forEach(function (id) { inIds[id] = true; });
      const use = function (id) { return !limitToIds || !!inIds[id]; };
      let solved = 0, marked = 0, review = 0;
      Object.keys(userAnswers || {}).forEach(function (id) { if (use(id)) solved++; });
      Object.keys(bookmarks || {}).forEach(function (id) { if (use(id)) marked++; });
      Object.keys(reviewStore.items || {}).forEach(function (id) { if (use(id)) review++; });
      return { solved: solved, marked: marked, review: review };
    }

    function studyResetExamLabel() {
      const conf = CATEGORIES[currentCategory] || {};
      const exams = conf.exams || [];
      for (let i = 0; i < exams.length; i++) {
        if (exams[i].id === currentExam) return exams[i].full;
      }
      return currentExam + '회';
    }

    function studyResetScopeLabel() {
      const conf = CATEGORIES[currentCategory] || {};
      const name = conf.title || '현재 종목';
      return currentExam === 0 ? name : studyResetExamLabel();
    }

    function viewModeStored() {
      try { return !!localStorage.getItem(VIEW_MODE_KEY); } catch (e) { return false; }
    }

    // 패널이 열릴 때·화면 상태가 바뀔 때 지울 건수를 다시 계산해 문구를 맞춘다.
    function refreshStudyResetScope() {
      const roundOpt = document.querySelector('[data-action="reset-scope"][data-scope="round"]');
      const allOpt = document.querySelector('[data-action="reset-scope"][data-scope="all"]');
      const roundTitle = document.getElementById('studyResetRoundTitle');
      const roundDesc = document.getElementById('studyResetRoundDesc');
      const allDesc = document.getElementById('studyResetAllDesc');
      if (!roundOpt || !roundTitle) return;

      const wholeCategory = currentExam === 0;
      const label = studyResetScopeLabel();
      const roundCount = countStudyRecords(currentScopeIds(), true);
      const roundTotal = roundCount.solved + roundCount.marked + roundCount.review;
      roundTitle.textContent = wholeCategory ? '현재 종목 전체 초기화' : '현재 회차만 초기화';
      if (roundDesc) {
        roundDesc.textContent = roundTotal > 0
          ? label + '의 푼 문제 ' + roundCount.solved + ' · 북마크 ' + roundCount.marked + ' · 복습 ' + roundCount.review +
            ' 기록을 지웁니다. ' + (wholeCategory ? '다른 시험 종목 기록은 그대로 남습니다.' : '다른 회차 기록은 그대로 남습니다.')
          : label + '에는 지울 기록이 없습니다.';
      }
      roundOpt.disabled = roundTotal === 0;

      const allCount = countStudyRecords(allScopeIds(), false);
      const allTotal = allCount.solved + allCount.marked + allCount.review;
      const hasViewMode = viewModeStored();
      if (allDesc) {
        allDesc.textContent = (allTotal > 0 || hasViewMode)
          ? '모든 시험 종목의 푼 문제 ' + allCount.solved + ' · 북마크 ' + allCount.marked + ' · 복습 큐 ' + allCount.review + '건과 보기 설정을 지웁니다. 되돌릴 수 없습니다.'
          : '지울 학습 기록이 없습니다.';
      }
      if (allOpt) allOpt.disabled = (allTotal === 0 && !hasViewMode);
    }

    const studyResetToggle = document.getElementById('studyResetToggle');
    const studyResetPanel = document.getElementById('studyResetPanel');
    const studyResetStatus = document.getElementById('studyResetStatus');
    let studyResetStatusTimer = null;

    function openResetPanel() {
      if (!studyResetPanel || !studyResetToggle) return;
      refreshStudyResetScope();
      studyResetPanel.hidden = false;
      studyResetToggle.setAttribute('aria-expanded', 'true');
      const first = studyResetPanel.querySelector('[data-action="reset-scope"]:not([disabled])');
      if (first) first.focus();
    }

    function closeResetPanel(focusBack) {
      if (!studyResetPanel || !studyResetToggle) return;
      studyResetPanel.hidden = true;
      studyResetToggle.setAttribute('aria-expanded', 'false');
      if (focusBack) studyResetToggle.focus();
    }

    window.toggleStudyResetPanel = function () {
      if (!studyResetPanel) return;
      if (studyResetPanel.hidden) openResetPanel();
      else closeResetPanel(true);
    };

    window.closeStudyResetPanel = function () { closeResetPanel(true); };

    function showStudyResetStatus(text) {
      if (!studyResetStatus) return;
      studyResetStatus.textContent = text;
      studyResetStatus.hidden = false;
      window.clearTimeout(studyResetStatusTimer);
      studyResetStatusTimer = window.setTimeout(function () { studyResetStatus.hidden = true; }, 6000);
    }

    window.applyStudyReset = function (scope) {
      if (scope !== 'round' && scope !== 'all') return;
      const state = {
        userAnswers: userAnswers,
        bookmarks: bookmarks,
        items: reviewStore.items,
        dismissed: reviewStore.dismissed
      };
      let statusText = '';

      if (scope === 'round') {
        const next = clearStudyRecords(state, currentScopeIds(), false);
        const label = studyResetScopeLabel();
        userAnswers = next.userAnswers;
        bookmarks = next.bookmarks;
        reviewStore.items = next.items;
        reviewStore.dismissed = next.dismissed;
        saveUserAnswers();
        saveBookmarks();
        saveReviewStore();
        focusId = null;
        focusIndex = 0;
        syncReviewQueue();
        statusText = label + ' 학습 기록을 초기화했습니다.';
      } else {
        const next = clearStudyRecords(state, [], true);
        userAnswers = next.userAnswers;
        bookmarks = next.bookmarks;
        reviewStore.items = next.items;
        reviewStore.dismissed = next.dismissed;
        try {
          STUDY_RESET_KEYS.forEach(function (key) { localStorage.removeItem(key); });
        } catch (e) {}
        focusMode = false;
        focusId = null;
        focusIndex = 0;
        shuffleOrder = {};
        reviewTab = 'due';
        syncViewButtons();
        statusText = '시험공부 학습 기록을 모두 초기화했습니다.';
      }

      closeResetPanel(false);
      updateStats();
      refreshReviewArea();
      renderQuestions();
      updateFilterBadge();
      showStudyResetStatus(statusText);
    };

    window.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && studyResetPanel && !studyResetPanel.hidden) closeResetPanel(true);
    });

    function reviewCardHtml(q, item) {
      const answerable = reviewItemAnswerable(item);
      const answered = !!item.last_reviewed_at;
      const correct = item.last_result === 'correct';
      // 채점 결과·해설·다음 일정은 '이번 턴에 방금 제출한 카드'에서만 보여 준다.
      // 다시 응답할 수 있는 상태(오늘 복습 대상이 됐거나 재시도를 연 경우)에는
      // 이전 정답과 해설을 숨기고 깨끗한 선택지로 다시 풀게 한다.
      const showResult = answered && !answerable;
      const stageText = item.review_count > 0 ? ('복습 ' + item.review_count + '회') : '새 문항';
      let choicesHtml = '';
      (q.options || []).forEach((optText, cIdx) => {
        const choiceNum = cIdx + 1;
        let cls = '';
        if (showResult) {
          if (choiceNum === q.answer) cls = 'correct';
          else if (choiceNum === item.last_selected && !correct) cls = 'wrong';
        }
        const actionAttr = answerable
          ? ` data-action="review-choice" data-id="${escapeHtml(q.id)}" data-choice="${choiceNum}"`
          : '';
        choicesHtml += `
          <div class="choice-row ${cls}"${actionAttr}>
            <div class="choice-circle">${circles[cIdx] || (cIdx + 1)}</div>
            <div class="choice-text">${escapeHtml(optText)}</div>
          </div>
        `;
      });
      return `
        <div class="q-card review-card${showResult ? ' is-done' : ''}" data-review-q="${escapeHtml(q.id)}" tabindex="-1">
          <div class="q-meta">
            <span class="q-badge">${escapeHtml(q.exam_name || '')}</span>
            <span class="q-badge">${escapeHtml(q.subject_name || '')}</span>
            <span class="review-stage">${escapeHtml(stageText)} · ${answerable ? '지금 복습' : ('다음 ' + escapeHtml(formatReviewTime(item.next_review_at)))}</span>
            <button type="button" class="q-mark" data-action="toggle-review" data-id="${escapeHtml(q.id)}" aria-pressed="true">큐에서 빼기</button>
          </div>
          <div class="q-prompt">${escapeHtml(q.question)}</div>
          <div class="choices-list">${choicesHtml}</div>
          <div class="exp-box${showResult ? ' show' : ''}">
            <div class="exp-header ${correct ? 'correct' : 'wrong'}">
              <span>정답: ${circles[q.answer - 1] || q.answer}</span>
              <span>${correct ? '정답입니다' : '오답입니다'}</span>
            </div>
            <div>${escapeHtml(q.explanation)}</div>
            <div class="review-next">
              <span>복습 ${item.review_count}회 · ${item.stage}단계</span>
              <span>다음 복습 <strong>${escapeHtml(formatReviewTime(item.next_review_at))}</strong></span>
            </div>
          </div>
        </div>
      `;
    }

    function renderReview() {
      const s = reviewSummary();
      updateReviewBadges();
      const listEl = document.getElementById('reviewList');
      const emptyEl = document.getElementById('reviewEmpty');
      if (!listEl) return;
      const list = reviewTab === 'all'
        ? s.all
        : s.all.filter(id => reviewStore.items[id].next_review_at <= s.now || !!reviewAnsweredNow[id]);
      listEl.innerHTML = '';
      if (!list.length) {
        if (emptyEl) {
          emptyEl.hidden = false;
          if (s.all.length) {
            const upcoming = s.all.map(id => reviewStore.items[id].next_review_at).filter(ts => ts > s.now).sort((a, b) => a - b)[0];
            emptyEl.innerHTML = '<strong>오늘 복습할 문항이 없습니다.</strong><br>다음 복습은 '
              + escapeHtml(upcoming ? formatReviewTime(upcoming) : '내일') + '입니다. 전체 복습 큐에서 예정 문항을 확인할 수 있어요.';
          } else {
            emptyEl.innerHTML = '<strong>복습 큐가 비어 있습니다.</strong><br>퀴즈에서 틀리거나 북마크한 문항이 자동으로 이곳에 쌓입니다.';
          }
        }
        return;
      }
      if (emptyEl) emptyEl.hidden = true;
      list.forEach((id) => {
        listEl.insertAdjacentHTML('beforeend', reviewCardHtml(s.index[id], reviewStore.items[id]));
      });
    }

    window.setReviewTab = function (tab) {
      reviewTab = tab === 'all' ? 'all' : 'due';
      const dueTab = document.getElementById('reviewDueTab');
      const allTab = document.getElementById('reviewAllTab');
      if (dueTab) {
        dueTab.classList.toggle('active', reviewTab === 'due');
        dueTab.setAttribute('aria-selected', reviewTab === 'due' ? 'true' : 'false');
      }
      if (allTab) {
        allTab.classList.toggle('active', reviewTab === 'all');
        allTab.setAttribute('aria-selected', reviewTab === 'all' ? 'true' : 'false');
      }
      renderReview();
    };

    // 복습 모드 채점: 일반 퀴즈 기록(userAnswers)은 건드리지 않고 복습 일정만 갱신한다.
    window.handleReviewChoice = function (qid, choiceNum) {
      const item = reviewStore.items[qid];
      const q = getQuestionIndex()[qid];
      if (!item || !q || !reviewItemAnswerable(item)) return;
      const now = Date.now();
      const isCorrect = (choiceNum === q.answer);
      item.review_count += 1;
      item.last_reviewed_at = now;
      item.last_selected = choiceNum;
      item.last_result = isCorrect ? 'correct' : 'wrong';
      if (isCorrect) {
        item.correct_count += 1;
        const step = Math.min(item.stage, REVIEW_STEPS_DAYS.length - 1);
        item.next_review_at = now + REVIEW_STEPS_DAYS[step] * REVIEW_DAY_MS;
        item.stage = Math.min(item.stage + 1, REVIEW_STEPS_DAYS.length);
      } else {
        item.wrong_count += 1;
        item.stage = 0;
        item.next_review_at = now + REVIEW_WRONG_DELAY_MS;
      }
      reviewAnsweredNow[qid] = now;
      saveReviewStore();
      updateReviewBadges();
      if (currentMode === 'review') {
        // 푼 카드만 갱신해 목록 스크롤 위치를 지킨다.
        const card = document.querySelector('#reviewList .review-card[data-review-q="' + qid + '"]');
        if (card) {
          card.outerHTML = reviewCardHtml(q, item);
          const updated = document.querySelector('#reviewList .review-card[data-review-q="' + qid + '"]');
          if (updated) {
            try { updated.focus({ preventScroll: true }); } catch (e) {}
          }
        } else {
          renderReview();
        }
      }
    };

    window.toggleReviewItem = function (qid) {
      if (!qid) return;
      if (reviewStore.items[qid]) {
        delete reviewStore.items[qid];
        reviewStore.dismissed[qid] = Date.now();
        delete reviewAnsweredNow[qid];
      } else {
        addReviewItem(qid, true);
      }
      saveReviewStore();
      refreshReviewArea();
      if (currentMode === 'quiz') renderQuestions();
    };

    // Helper functions
    function escapeHtml(str) {
      if (!str) return '';
      return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
    }

    // Panel File/URL Helper
    window.setSourceType = function(type) {
      const btnFile = document.getElementById('btnSourceFile');
      const btnUrl = document.getElementById('btnSourceUrl');
      const grpFile = document.getElementById('fileInputGroup');
      const grpUrl = document.getElementById('urlInputGroup');
      if (type === 'file') {
        btnFile.classList.add('active');
        btnUrl.classList.remove('active');
        grpFile.style.display = 'block';
        grpUrl.style.display = 'none';
      } else {
        btnFile.classList.remove('active');
        btnUrl.classList.add('active');
        grpFile.style.display = 'none';
        grpUrl.style.display = 'block';
      }
    };

    window.handleFileSelect = function(e) {
      const file = e.target.files[0];
      if (file) {
        document.getElementById('dropFileName').textContent = `선택된 파일: ${file.name} (${Math.round(file.size/1024)} KB)`;
        if (!document.getElementById('newCategoryTitle').value) {
          document.getElementById('newCategoryTitle').value = file.name.replace(/\\.[^/.]+$/, "");
        }
      }
    };

    window.requestAnalysis = function() {
      const title = document.getElementById('newCategoryTitle').value.trim();
      const url = document.getElementById('studyUrlInput').value.trim();
      const fileInput = document.getElementById('studyFileInput');
      const hasFile = fileInput.files && fileInput.files.length > 0;
      
      if (!title) {
        alert('시험명 또는 카테고리 제목을 입력해 주세요.');
        return;
      }
      if (!hasFile && !url) {
        alert('분석할 문서 파일(PDF/TXT/MD)을 첨부하거나 웹 URL 링크를 입력해 주세요.');
        return;
      }

      alert(`[분석 요청 접수]\\n카테고리: ${title}\\n\\n피클 비서가 엑사원 AI를 가동하여 핵심 요약과 실전 퀴즈를 생성합니다.\\n채팅창에서도 즉시 확인하실 수 있습니다!`);
      addResourcePanel.classList.remove('show');
    };

    // ---- 이벤트 위임 ----
    // CSP script-src 에서 'unsafe-inline' 을 쓰지 않으므로 인라인 onclick/oninput/onchange 대신
    // data-action 속성 하나로 모아 문서 레벨에서 위임 처리한다.
    function closestAction(el) {
      return (el && el.closest) ? el.closest('[data-action]') : null;
    }

    document.addEventListener('click', function (e) {
      const el = closestAction(e.target);
      if (!el) return;
      const action = el.getAttribute('data-action');
      if (action === 'source-type') {
        window.setSourceType(el.getAttribute('data-type'));
      } else if (action === 'pick-file') {
        const input = document.getElementById('studyFileInput');
        if (input) input.click();
      } else if (action === 'request-analysis') {
        window.requestAnalysis();
      } else if (action === 'select-choice') {
        if (window.handleSelectChoice) {
          window.handleSelectChoice(el.getAttribute('data-id'), parseInt(el.getAttribute('data-choice'), 10));
        }
      } else if (action === 'toggle-bookmark') {
        if (window.toggleBookmark) window.toggleBookmark(el.getAttribute('data-id'));
      } else if (action === 'toggle-review') {
        if (window.toggleReviewItem) window.toggleReviewItem(el.getAttribute('data-id'));
      } else if (action === 'review-choice') {
        if (window.handleReviewChoice) window.handleReviewChoice(el.getAttribute('data-id'), parseInt(el.getAttribute('data-choice'), 10));
      } else if (action === 'review-tab') {
        if (window.setReviewTab) window.setReviewTab(el.getAttribute('data-tab'));
      } else if (action === 'view-mode') {
        if (window.setStudyViewMode) window.setStudyViewMode(el.getAttribute('data-view'));
      } else if (action === 'reset-open') {
        if (window.toggleStudyResetPanel) window.toggleStudyResetPanel();
      } else if (action === 'reset-scope') {
        if (window.applyStudyReset) window.applyStudyReset(el.getAttribute('data-scope'));
      } else if (action === 'reset-cancel') {
        if (window.closeStudyResetPanel) window.closeStudyResetPanel();
      } else if (action === 'shuffle-toggle') {
        if (window.toggleStudyShuffle) window.toggleStudyShuffle();
      } else if (action === 'shuffle-again') {
        if (window.reshuffleStudyQuestions) window.reshuffleStudyQuestions();
      } else if (action === 'focus-prev') {
        if (window.moveStudyFocus) window.moveStudyFocus(-1);
      } else if (action === 'focus-next') {
        if (window.moveStudyFocus) window.moveStudyFocus(1);
      } else if (action === 'summary-filter') {
        if (window.setSummaryFilter) window.setSummaryFilter(el.getAttribute('data-filter'));
      } else if (action === 'ismsp-filter') {
        if (window.setIsmspFilter) window.setIsmspFilter(el.getAttribute('data-filter'));
      }
    });

    document.addEventListener('input', function (e) {
      const el = e.target;
      if (!el || !el.getAttribute) return;
      const action = el.getAttribute('data-action');
      if (action === 'summary-search') window.handleSummarySearch(el.value);
      else if (action === 'ismsp-search') window.handleIsmspSearch(el.value);
    });

    document.addEventListener('change', function (e) {
      const el = e.target;
      if (!el || !el.getAttribute) return;
      if (el.getAttribute('data-action') === 'file-select') window.handleFileSelect(e);
    });

    document.addEventListener('keydown', function (e) {
      // 한 문제씩 모드에서 좌우 화살표로 이동(PC 키보드)
      if (currentMode !== 'quiz' || !focusMode) return;
      const tag = (e.target && e.target.tagName) || '';
      if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
      if (e.key === 'ArrowLeft') { e.preventDefault(); if (window.moveStudyFocus) window.moveStudyFocus(-1); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); if (window.moveStudyFocus) window.moveStudyFocus(1); }
    });

    document.addEventListener('keydown', function (e) {
      // 키보드 접근성: Enter/Space 로 data-action 요소를 실행한다(버튼이 아닌 div 등).
      if (e.key !== 'Enter' && e.key !== ' ') return;
      const el = closestAction(e.target);
      if (!el || el.tagName === 'BUTTON' || el.tagName === 'INPUT') return;
      e.preventDefault();
      el.click();
    });

    // ---- 모바일 학습 탐색 드로어 · 모드/과목 칩 이동 · 적용 개수 배지 ----
    const studyRail = document.getElementById('studyRail');
    const studyBackdrop = document.getElementById('studyBackdrop');
    const studyRailClose = document.getElementById('studyRailClose');
    const studyFilterOpenBtn = document.getElementById('studyFilterOpenBtn');
    const studyApplyBtn = document.getElementById('studyApplyBtn');
    const mobileModeSlot = document.getElementById('mobileModeSlot');
    const mobileSubjSlot = document.getElementById('mobileSubjSlot');
    const railModeSection = document.getElementById('railModeSection');
    let railRaf = null;   // is-open 을 붙이려는 프레임(열기→같은 프레임 닫기 경합 차단)
    let railOpen = false;

    function studyFilterCount() {
      let n = 0;
      if (currentCategory !== 'cppg') n += 1;
      if (currentExam !== 1) n += 1;
      if (currentSubj !== 0) n += 1;
      if (wrongOnly) n += 1;
      if (bookmarksOnly) n += 1;
      return n;
    }

    function updateFilterBadge() {
      const badge = document.getElementById('studyFilterBadge');
      if (badge) {
        const n = studyFilterCount();
        badge.textContent = n;
        badge.classList.toggle('is-zero', n === 0);
      }
      const applyCount = document.getElementById('studyApplyCount');
      if (applyCount) applyCount.textContent = '(' + getFilteredQuestions().length + '문항)';
    }

    function cancelRailRaf() {
      if (railRaf !== null) {
        window.cancelAnimationFrame(railRaf);
        railRaf = null;
      }
    }

    function openStudyRail() {
      if (!studyRail || !studyBackdrop) return;
      railOpen = true;
      studyBackdrop.hidden = false;
      document.body.classList.add('study-rail-open');
      if (studyFilterOpenBtn) studyFilterOpenBtn.setAttribute('aria-expanded', 'true');
      cancelRailRaf();
      railRaf = window.requestAnimationFrame(function () {
        railRaf = window.requestAnimationFrame(function () {
          railRaf = null;
          if (!railOpen) return;
          studyRail.classList.add('is-open');
          studyBackdrop.classList.add('is-open');
          if (studyRailClose) studyRailClose.focus();
        });
      });
    }

    function closeStudyRail() {
      if (!studyRail || !studyBackdrop) return;
      railOpen = false;
      cancelRailRaf();
      studyRail.classList.remove('is-open');
      studyBackdrop.classList.remove('is-open');
      document.body.classList.remove('study-rail-open');
      if (studyFilterOpenBtn) {
        studyFilterOpenBtn.setAttribute('aria-expanded', 'false');
        studyFilterOpenBtn.focus();
      }
      window.setTimeout(function () { studyBackdrop.hidden = true; }, 220);
    }

    // 회차·과목을 고르면 바로 문제로 돌아온다(모바일에서 긴 목록 없이 풀이 지속).
    function maybeCloseStudyRail() {
      if (window.innerWidth < 1024 && studyRail && studyRail.classList.contains('is-open')) closeStudyRail();
    }

    if (studyFilterOpenBtn) {
      studyFilterOpenBtn.addEventListener('click', function () {
        if (railOpen || (studyRail && studyRail.classList.contains('is-open'))) closeStudyRail();
        else openStudyRail();
      });
    }
    if (studyRailClose) studyRailClose.addEventListener('click', closeStudyRail);
    if (studyApplyBtn) studyApplyBtn.addEventListener('click', closeStudyRail);
    if (studyBackdrop) studyBackdrop.addEventListener('click', closeStudyRail);
    window.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && (railOpen || (studyRail && studyRail.classList.contains('is-open')))) closeStudyRail();
    });

    function mountStudyControls() {
      railMobileMount = window.innerWidth < 1024;
      if (railMobileMount) {
        if (mobileModeSlot && modeNavGrid.parentNode !== mobileModeSlot) mobileModeSlot.appendChild(modeNavGrid);
        if (mobileSubjSlot && subjPills.parentNode !== mobileSubjSlot) mobileSubjSlot.appendChild(subjPills);
      } else {
        if (railModeSection && modeNavGrid.parentNode !== railModeSection) railModeSection.appendChild(modeNavGrid);
        const railSubj = document.getElementById('railSubjSection');
        if (railSubj && subjPills.parentNode !== railSubj) railSubj.appendChild(subjPills);
      }
      if (railModeSection) railModeSection.hidden = railMobileMount;
      syncRailVisibility();
      updateFilterBadge();
    }

    let studyMountTimer = null;
    window.addEventListener('resize', function () {
      window.clearTimeout(studyMountTimer);
      studyMountTimer = window.setTimeout(function () {
        mountStudyControls();
        if (window.innerWidth >= 1024 && studyRail && studyRail.classList.contains('is-open')) closeStudyRail();
      }, 120);
    });

    // Initial Load — 같은 탭에서 이미 연 적이 있으면(sessionStorage) 비밀번호를 다시 묻지 않는다.
    loadReviewStore();
    (async function bootstrapStudy() {
      let saved = null;
      try { saved = sessionStorage.getItem(CPPG_SESSION_KEY); } catch (e) { saved = null; }
      if (saved && window.CPPG_ENC) {
        try {
          await decryptCppgData(saved);
        } catch (e) {
          try { sessionStorage.removeItem(CPPG_SESSION_KEY); } catch (_) {}
        }
      }
      syncReviewQueue();
      updateReviewBadges();
      switchCategory('cppg');
      syncViewButtons();
      syncShuffleButton();
      mountStudyControls();
    })();
  </script>
</body>
</html>
"""

# 제휴 카드는 설정에 허용된 URL 이 있을 때만 렌더링한다(없으면 빈 문자열 → 주석만 남는다).
_affiliate_html = monetization.affiliate_html()
html_content = html_content.replace('__STUDY_AFFILIATE__', _affiliate_html)
if _affiliate_html:
    html_content = html_content.replace(
        '</head>', '<style id="ia-affiliate-style">' + monetization.AFFILIATE_CSS + '</style>\n</head>', 1)

with open(out_path, 'w', encoding='utf-8') as f:
    # 데이터 스크립트 캐시 무력화: 배포 직후에도 항상 새 문제·요약이 보이도록 빌드 시각을 쿼리로 붙인다
    import time as _t
    _ver = _t.strftime('%Y%m%d%H%M')
    for _name in ('cppg_questions.enc.js', 'infosec_exam_data.js', 'custom_study.js'):
        html_content = html_content.replace(
            f'<script src="{_name}"></script>',
            f'<script src="{_name}?v={_ver}"></script>',
        )
    f.write(harden_html(ui_shell.apply(html_content, 'study')))

print("Successfully regenerated study.html with normalized questions and robust rendering!")
