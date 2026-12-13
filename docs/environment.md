# Environment Documentation

## System & Tools Inventory (Inspected at Phase 0)

| Tool / Component | Status | Details |
|---|---|---|
| OS | Available | Windows |
| Python | Available | Python 3.12.3 |
| Python Packages (Installed) | Partial | `pandas 2.3.3`, `numpy 2.5.3`, `SQLAlchemy 2.0.31`, `PyMySQL 1.1.1`, `mysql-connector-python 26.7.0`, `openpyxl 3.1.5`, `tabulate 0.9.0` |
| Python Packages (Needed for Phase 1 & 6) | To Install | `scikit-learn`, `matplotlib`, `seaborn`, `jupyter`, `ipykernel`, `joblib` |
| Database (MySQL / MariaDB) | Available & Running | `10.6.28-MariaDB` (`mysql.exe` at `C:\laragon\bin\mysql\mariadb-10.4.32-winx64\bin\mysql.exe`, server running on `localhost:3306`) |
| Pentaho Data Integration (PDI) | Installed | `D:\pentaho\data-integration` with `mysql-connector-java-8.0.28.jar` in `lib/` |
| Tableau Desktop | Not Detected | Not found in `C:\Program Files\Tableau` or `C:\Program Files (x86)\Tableau`. Tableau specifications, SQL views, calculated fields, and workbook setup guide will be prepared for Tableau Desktop / Tableau Public. |
| Git & GitHub | Available | Git configured (`credential.helper=manager`). Remote `https://github.com/ahmadfachrialbar/tokopedia-customer-satisfaction-dwbi.git` reachable using `http.sslBackend=openssl`. |

## Database Connection Configuration

Credentials are **never** hardcoded or committed to Git. Use environment variables or a local `.env` file (ignored by `.gitignore`):

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=tokopedia_dw
```
