from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Book(BaseModel):
    id: int
    ten_sach: str
    tac_gia: str
    nam_xuat_ban: int
    so_luong: int

danh_sach_sach = [
    {
        "id": 1,
        "ten_sach": "Nhà Giả Kim",
        "tac_gia": "Paulo Coelho",
        "nam_xuat_ban": 1988,
        "so_luong": 5
    },
    {
        "id": 2,
        "ten_sach": "Dế Mèn Phiêu Lưu Ký",
        "tac_gia": "Tô Hoài",
        "nam_xuat_ban": 1941,
        "so_luong": 8
    },
    {
        "id": 3,
        "ten_sach": "Tuổi Thơ Dữ Dội",
        "tac_gia": "Phùng Quán",
        "nam_xuat_ban": 1988,
        "so_luong": 6
    }
]

@app.post("/api/v1/books", response_model=Book)
def them_sach(book: Book):
    danh_sach_sach.append(book.model_dump())
    return book

@app.get("/api/v1/books", response_model=list[Book])
def lay_danh_sach_sach():
    return danh_sach_sach

@app.get("/api/v1/books/{book_id}", response_model=Book)
def lay_chi_tiet_sach(book_id: int):
    for sach in danh_sach_sach:
        if sach["id"] == book_id:
            return sach

    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy sách với id: {book_id}"
    )

@app.put("/api/v1/books/{book_id}", response_model=Book)
def cap_nhat_sach(book_id: int, book: Book):
    for index in range(len(danh_sach_sach)):
        if danh_sach_sach[index]["id"] == book_id:
            danh_sach_sach[index] = book.model_dump()
            return danh_sach_sach[index]

    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy sách với id: {book_id}"
    )

@app.delete("/api/v1/books/{book_id}", response_model=Book)
def xoa_sach(book_id: int):
    for index in range(len(danh_sach_sach)):
        if danh_sach_sach[index]["id"] == book_id:
            sach_da_xoa = danh_sach_sach.pop(index)
            return sach_da_xoa

    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy sách với id: {book_id}"
    )