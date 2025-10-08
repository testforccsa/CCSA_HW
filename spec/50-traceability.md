# 50 – Traceability Matrix

此文件確保每個 **規格目標 (Goal)** 皆可追溯至 **任務 (Task)**、**Commit/PR**、**測試案例 (Test Case)**，以符合 SDD 原則。

---

## 🔍 規格追蹤表

| 規格目標 | 任務編號 | Commit / PR | 測試案例 |
|-----------|-----------|--------------|------------|
| G1 模組化後端 | T-001 | `feat/backend-refactor` | `test_routes.py` |
| G2 加入測試 | T-002 | `test/add-unit-tests` | `pytest` |
| G3 安全性強化 | T-003 | `fix/nginx-security` | `test_security_headers.py` |
| G4 文件完善 | T-004 | `docs/update-readme` | - |
| G5 版本追蹤 | T-005 | `chore/add-tags-trace` | - |
| G6 AI 協作紀錄 | T-006 | `docs/add-ai-log` | - |

---

## 🧾 說明
- 每個 commit 皆應以 Conventional Commit 命名，並關聯對應任務。  
- 測試結果需能明確驗證目標是否達成。  
- 本表於專案最終提交時需完整更新。

> 本文件確保從規格 (Spec) → 任務 (Task) → Commit → 測試 (Test) 的鏈結清晰可驗證，達成可審查與可追蹤的開發流程。
