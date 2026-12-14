# MonteWeb

MonteWeb is a lightweight, deployable, browser-native relational database studio that lets users create, import, inspect, modify, and export databases offline without a backend server or external runtime dependencies. Originally built around importing SQL dump files (such as MariaDB/MySQL and SQLite SQL dumps) and editing them directly in the browser for later export, MonteWeb now runs as a self-contained single-file HTML application backed by local **IndexedDB** persistence.

---

![MonteWeb](https://raw.githubusercontent.com/mdbench/MonteWeb/master/demo.png)

---

## Key Features

* **Multi-Database & Table Management**
  * Create, rename, and drop multiple local databases in the sidebar.
  * Create tables visually via a column builder (`PRIMARY KEY`, `NOT NULL`, and default values) or through SQL statements.
  * Filter tables quickly from the sidebar and switch context via a live database/table breadcrumb bar.
* **Interactive Data Browsing & Editing**
  * Paginated grid view (`25`, `50`, `100`, or `500` rows per page) with live row filtering and column sorting.
  * Double-click any cell for quick inline editing, open the row editor modal for full-record updates, or select multiple rows for batch deletion.
  * Insert new rows through a schema-aware form with type coercion and auto-incrementing integer primary keys.
* **Schema & Structure Editor**
  * Inspect column ordering, types, primary key markers, nullability, and defaults.
  * Add new columns (with optional default values) or drop existing columns.
* **Browser SQL Console**
  * Execute `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE`, `TRUNCATE`, and `SHOW TABLES` statements.
  * Supports `WHERE` clauses (`=`, `!=`/`<>`, `<`, `<=`, `>`, `>=`, `LIKE`/`NOT LIKE`, `IN`, `IS NULL`/`IS NOT NULL`), `GROUP BY`, aggregates (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX` with `AS` aliases), `ORDER BY`, and `LIMIT`/`OFFSET`.
  * Includes SQL snippets, a recent-query history dropdown, and `Ctrl+Enter` / `Cmd+Enter` execution.
* **Chunked Import & Export Engine**
  * **Import:** Binary SQLite 3 files (`.db`, `.sqlite`, `.sqlite3` via B-tree leaf and record decoding), SQL dump files/pasted SQL (`.sql`, `.txt`), JSON arrays or database objects (`.json`), and CSV files (`.csv`), processed in configurable chunks (`250`, `1,000`, `2,500`, or `5,000` rows per chunk) with a live progress panel.
  * **Export:** Download full databases as `.sql` or `.json`, or export the active table as `.sql` or `.csv`.
* **Table Operations & Theme Support**
  * Rename tables, duplicate a table's structure and rows, truncate all rows, or drop a table.
  * Switch between **Dark Mode** and **Light Mode** with preference persistence in `localStorage`.

## Supported Column Types

MonteWeb supports type coercion and schema definitions for:

* `TEXT`
* `INTEGER`
* `REAL`
* `BOOLEAN`
* `DATETIME`
* `VARCHAR(255)`

## Due-Outs
- Add cloud capability

## Want to contribute?
Send me a pull request.