# devtool-py-k8s-manifest-validator — Kubernetes Deployment Readiness, Resource Limits & Security Validator

> Audits Kubernetes Pod/Deployment manifests (JSON/YAML-subset) for missing CPU/memory limits, missing liveness/readiness probes, privileged containers, and hostNetwork risks.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Audits Kubernetes Pod/Deployment manifests (JSON/YAML-subset) for missing CPU/memory limits, missing liveness/readiness probes, privileged containers, and hostNetwork risks.

**AR (مدقق ملفات Kubernetes لفحص حدود الموارد والأمان وجاهزية التشغيل):** يفحص ملفات نشر Kubernetes للتأكد من تحديد سقف المعالج والذاكرة وفحوصات الجاهزية ومنع صلاحيات الجذر الخطرة.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-k8s-manifest-validator.git
cd devtool-py-k8s-manifest-validator
python core.py deployment.json
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-k8s-manifest-validator)
