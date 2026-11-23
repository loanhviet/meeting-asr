# Database Schema Reference

Cơ sở dữ liệu được tạo thử trong thư mục tạm bằng `JobStore`, rồi đọc bằng PRAGMA và sqlite_master. Không đọc hoặc sửa DB cuộc họp hiện có. ERD đã được so từng tên bảng, cột, declared type và khóa chính với kết quả này.

Nguồn: [jobs.py](../../src/meeting_asr/jobs.py) · [ERD](views/10-entity-relationship-diagram.md) · [Kết quả kiểm tra](validation/implementation-checks.json).

Có sáu bảng nghiệp vụ; SQLite có thêm sqlite_sequence phục vụ AUTOINCREMENT. Dùng WAL, không khai báo FOREIGN KEY. Các quan hệ job_id được kiểm soát bởi logic ứng dụng, không có ON DELETE CASCADE. `summary_template` được bổ sung lúc startup nếu chưa tồn tại; đây không phải hệ migration có version.


## ask_answers

| Cột | Kiểu SQLite | NOT NULL | Vị trí trong PK | Mặc định |
|---|---|---|---|---|
| `id` | INTEGER | False | 1 | `None` |
| `job_id` | TEXT | True | 0 | `None` |
| `revision` | INTEGER | True | 0 | `None` |
| `created` | REAL | True | 0 | `None` |
| `request_key` | TEXT | True | 0 | `None` |
| `payload` | TEXT | True | 0 | `None` |

```sql
CREATE TABLE ask_answers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, job_id TEXT NOT NULL,
                    revision INTEGER NOT NULL, created REAL NOT NULL,
                    request_key TEXT NOT NULL, payload TEXT NOT NULL,
                    UNIQUE(job_id, request_key)
                );
```

## edit_events

| Cột | Kiểu SQLite | NOT NULL | Vị trí trong PK | Mặc định |
|---|---|---|---|---|
| `id` | INTEGER | False | 1 | `None` |
| `job_id` | TEXT | True | 0 | `None` |
| `revision` | INTEGER | True | 0 | `None` |
| `kind` | TEXT | True | 0 | `None` |
| `created` | REAL | True | 0 | `None` |
| `changes` | TEXT | True | 0 | `None` |

```sql
CREATE TABLE edit_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT, job_id TEXT NOT NULL,
                    revision INTEGER NOT NULL, kind TEXT NOT NULL, created REAL NOT NULL,
                    changes TEXT NOT NULL
                );
```

## edits

| Cột | Kiểu SQLite | NOT NULL | Vị trí trong PK | Mặc định |
|---|---|---|---|---|
| `job_id` | TEXT | True | 1 | `None` |
| `turn_id` | TEXT | True | 2 | `None` |
| `text` | TEXT | False | 0 | `None` |
| `reviewed` | INTEGER | True | 0 | `0` |

```sql
CREATE TABLE edits (
                    job_id TEXT NOT NULL, turn_id TEXT NOT NULL, text TEXT,
                    reviewed INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (job_id, turn_id)
                );
```

## jobs

| Cột | Kiểu SQLite | NOT NULL | Vị trí trong PK | Mặc định |
|---|---|---|---|---|
| `id` | TEXT | False | 1 | `None` |
| `filename` | TEXT | True | 0 | `None` |
| `source` | TEXT | True | 0 | `None` |
| `status` | TEXT | True | 0 | `None` |
| `stage` | TEXT | True | 0 | `None` |
| `progress` | REAL | True | 0 | `0` |
| `error` | TEXT | False | 0 | `None` |
| `created` | REAL | True | 0 | `None` |
| `revision` | INTEGER | True | 0 | `0` |
| `summary_revision` | INTEGER | False | 0 | `None` |
| `kind` | TEXT | True | 0 | `'pipeline'` |
| `summary_json` | TEXT | False | 0 | `None` |
| `summary_error` | TEXT | False | 0 | `None` |
| `summary_template` | TEXT | False | 0 | `'project'` |

```sql
CREATE TABLE jobs (
                    id TEXT PRIMARY KEY, filename TEXT NOT NULL, source TEXT NOT NULL,
                    status TEXT NOT NULL, stage TEXT NOT NULL, progress REAL NOT NULL DEFAULT 0,
                    error TEXT, created REAL NOT NULL, revision INTEGER NOT NULL DEFAULT 0,
                    summary_revision INTEGER, kind TEXT NOT NULL DEFAULT 'pipeline',
                    summary_json TEXT, summary_error TEXT
                , summary_template TEXT DEFAULT 'project');
```

## speaker_assignments

| Cột | Kiểu SQLite | NOT NULL | Vị trí trong PK | Mặc định |
|---|---|---|---|---|
| `job_id` | TEXT | True | 1 | `None` |
| `turn_id` | TEXT | True | 2 | `None` |
| `speaker` | TEXT | True | 0 | `None` |

```sql
CREATE TABLE speaker_assignments (
                    job_id TEXT NOT NULL, turn_id TEXT NOT NULL, speaker TEXT NOT NULL,
                    PRIMARY KEY (job_id, turn_id)
                );
```

## speakers

| Cột | Kiểu SQLite | NOT NULL | Vị trí trong PK | Mặc định |
|---|---|---|---|---|
| `job_id` | TEXT | True | 1 | `None` |
| `speaker` | TEXT | True | 2 | `None` |
| `name` | TEXT | True | 0 | `None` |

```sql
CREATE TABLE speakers (
                    job_id TEXT NOT NULL, speaker TEXT NOT NULL, name TEXT NOT NULL,
                    PRIMARY KEY (job_id, speaker)
                );
```

## Filesystem Persistence

```text
results/jobs/
  jobs.sqlite3
  worker.lock
  <job_id>/
    audio.wav | audio.mp3 | audio.m4a
    artifacts/
      minutes.json
      transcript.json
      diarization.rttm
      diarsignals.json
      run.json
      summary_status.json
      dicow-provenance.json       # DiCoW only
      dicow-author-output.json    # DiCoW only
      dicow-runtime.log           # subprocess run; cache miss
```

`minutes.json` là đầu ra gốc của pipeline. GET result hợp nhất bản gốc với edits, assignments, speaker names và jobs.summary_json; không chuẩn hóa transcript thành bảng. Job summary-only cập nhật summary_json/summary_revision trong SQL. File gốc không bị sửa bởi thao tác review; chạy lại pipeline có thể ghi lại artifact của lần chạy đó.

`turn_id` tham chiếu lượt trong JSON, không phải FK tới bảng turns. `speakers` chỉ chứa tên do người dùng đặt, nên assignments không phụ thuộc vào việc một dòng speakers đã tồn tại. `ask_answers` có UNIQUE(job_id, request_key); GET trả tối đa 20 dòng gần nhất nhưng không xóa các dòng cũ. Job list trả tối đa 50 job, history trả tối đa 100 sự kiện.
