"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    # HOAN_THIEN
    hang = LinkedQueue()
    hang.enqueue("DG-1")
    hang.enqueue("DG-2")
    hang.enqueue("DG-3")
    assert hang.roi_hang("DG-3") is True
    hang.enqueue("DG-4")
    assert hang.to_list() == ["DG-1", "DG-2", "DG-4"]
    assert hang.size() == 3


def test_roi_don_giat_dau_hang():
    # HOAN_THIEN
    hang = LinkedQueue()
    hang.enqueue("DG-1")
    hang.enqueue("DG-2")
    assert hang.roi_hang("DG-1") is True
    assert hang.dequeue() == "DG-2"
    assert hang.is_empty()
