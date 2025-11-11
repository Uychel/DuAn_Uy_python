# ------------------- GIAO DIỆN CHÍNH -------------------
import tkinter as tk
from tkinter import ttk, messagebox
from common.get_danhmuc import  get_all_danhmuc
from common.insertdanhmuc import insert_danhmuc
from common.update_danhmuc import update_danhmuc
from common.delete_danhmuc import delete_danhmuc
def load_data():
    """Hiển thị danh sách danh mục lên bảng."""
    for row in tree.get_children():
        tree.delete(row)
    data = get_all_danhmuc()
    for item in data:
        tree.insert("", "end", values=(item["id"], item["ten_danhmuc"], item["mo_ta"]))
def on_select(event):
    # Xử lý khi chọn item, ví dụ:
    selected_item = tree.selection()[0]
    print(tree.item(selected_item, "values"))
def insert_danhmuc():
    ten = entry_ten.get().strip()
    mota = entry_mota.get().strip()
    if not ten:
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập tên danh mục!")
        return
    insert_danhmuc(ten, mota)
    load_data()
    entry_ten.delete(0, tk.END)
    entry_mota.delete(0, tk.END)
    messagebox.showinfo("Thành công", "Thêm danh mục thành công!")

def delete_danhmuc():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục cần xóa!")
        return
    id = tree.item(selected[0])["values"][0]
    if messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa danh mục này không?"):
        delete_danhmuc(id)
        load_data()
        messagebox.showinfo("Đã xóa", f"Đã xóa danh mục ID {id}")
def update_danhmuc():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục để cập nhật!")
        return
    id = tree.item(selected[0])["values"][0]
    ten = entry_ten.get().strip()
    mota = entry_mota.get().strip()
    if not ten:
        messagebox.showwarning("Thiếu dữ liệu", "Tên danh mục không được để trống!")
        return
    update_danhmuc(id, ten, mota)
    load_data()
    messagebox.showinfo("Cập nhật", "Cập nhật danh mục thành công!")

root = tk.Tk()
root.title("🎵 Quản lý Danh mục Âm nhạc")
root.geometry("650x450")
root.resizable(False, False)

# --- Khung nhập thông tin ---
frame_top = tk.LabelFrame(root, text="Thông tin danh mục", padx=10, pady=10)
frame_top.pack(fill="x", padx=10, pady=10)

tk.Label(frame_top, text="Tên danh mục:").grid(row=0, column=0, sticky="w")
entry_ten = tk.Entry(frame_top, width=40)
entry_ten.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_top, text="Mô tả:").grid(row=1, column=0, sticky="w")
entry_mota = tk.Entry(frame_top, width=40)
entry_mota.grid(row=1, column=1, padx=5, pady=5)

# --- Các nút chức năng ---
frame_btn = tk.Frame(root)
frame_btn.pack(pady=5)

btn_them = tk.Button(frame_btn, text="➕ Thêm", bg="#27ae60", fg="white", width=12, command=insert_danhmuc)
btn_them.grid(row=0, column=0, padx=5)

btn_sua = tk.Button(frame_btn, text="🖊 Cập nhật", bg="#f1c40f", fg="black", width=12, command=update_danhmuc)
btn_sua.grid(row=0, column=1, padx=5)

btn_xoa = tk.Button(frame_btn, text="❌ Xóa", bg="#e74c3c", fg="white", width=12, command=delete_danhmuc)
btn_xoa.grid(row=0, column=2, padx=5)

# --- Bảng hiển thị danh mục ---
columns = ("id", "tendm", "mota")
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
tree.heading("id", text="ID")
tree.heading("tendm", text="Tên danh mục")
tree.heading("mota", text="Mô tả")

tree.column("id", width=60)
tree.column("tendm", width=200)
tree.column("mota", width=300)

tree.bind("<<TreeviewSelect>>", on_select)
tree.pack(fill="both", expand=True, padx=10, pady=10)

# --- Tải dữ liệu ban đầu ---
load_data()

# --- Chạy chương trình ---
root.mainloop()