# Praktikum 11 — Azure Functions: Kategori PM2.5

HTTP Function (Python v2 model) yang mengembalikan kategori PM2.5 dari query `?pm25=`.

## Struktur

| File | Fungsi |
|---|---|
| `function_app.py` | Definisi function + logika `kategori_pm25` |
| `test_function_app.py` | Unit test (pytest) |
| `host.json` | Konfigurasi global Function App |
| `requirements.txt` | Dependency (`azure-functions`) |
| `local.settings.json` | Setting lokal (tidak ikut deploy) |
| `.github/workflows/ci.yml` | CI: ruff + pytest |

## Jalankan lokal

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt ruff pytest

ruff check .
pytest -v

func start
# di terminal lain:
curl "http://localhost:7071/api/kategori?pm25=60"
```

Contoh respons:

| Request | Hasil |
|---|---|
| `?pm25=10` | `{"pm25": 10.0, "kategori": "baik"}` |
| `?pm25=40` | `sedang` |
| `?pm25=100` | `tidak sehat` |
| `?pm25=200` | `sangat tidak sehat` |
| tanpa `pm25` / `-1` / `abc` | HTTP 400 |

Batas kategori: `<= 15.5` baik, `<= 55.4` sedang, `<= 150.4` tidak sehat, sisanya sangat tidak sehat.

## Deploy lewat Azure Portal

1. **Create resource → Function App**
   - Subscription: Azure for Students
   - Resource Group: baru (mis. `rg-pm25`)
   - Nama: unik global (mis. `func-pm25-<namamu>`)
   - Runtime **Python 3.12**, OS **Linux**
   - Hosting **Consumption (Serverless)**, Storage baru
2. **Configuration → Application settings**, tambahkan:
   - `SCM_DO_BUILD_DURING_DEPLOYMENT = true`
   - `ENABLE_ORYX_BUILD = true`
3. **Deploy kode** (pilih salah satu):
   - VS Code: extension Azure Functions → *Deploy to Azure…*
   - Web: zip isi folder ini (kecuali `.venv`, `test_*`, `.git`, `.github`), lalu
     Function App → **Advanced Tools (Kudu)** → `https://<app>.scm.azurewebsites.net/ZipDeployUI` → upload zip.
4. **Tes:** Function App → **Functions → kategori → Get Function URL**, buka `...?pm25=60`.
5. **Hapus Resource Group** setelah selesai agar kredit tidak terpakai.
