import pytest

from function_app import kategori_pm25


def test_kategori():
    assert kategori_pm25(10) == "baik"
    assert kategori_pm25(40) == "sedang"
    assert kategori_pm25(100) == "tidak sehat"
    assert kategori_pm25(200) == "sangat tidak sehat"


@pytest.mark.parametrize(
    "nilai,harapan",
    [
        (0, "baik"),
        (15.5, "baik"),
        (15.6, "sedang"),
        (55.4, "sedang"),
        (55.5, "tidak sehat"),
        (150.4, "tidak sehat"),
        (150.5, "sangat tidak sehat"),
    ],
)
def test_batas_kategori(nilai, harapan):
    assert kategori_pm25(nilai) == harapan


def test_negatif_ditolak():
    with pytest.raises(ValueError):
        kategori_pm25(-1)
