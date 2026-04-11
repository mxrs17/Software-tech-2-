import tkinter as tk
from tkinter import messagebox
import time

class Contact:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.left = None
        self.right = None


class ContactDirectory:
    def __init__(self):
        self.root = None

    def insert(self, root, name, phone):
        if root is None:
            return Contact(name, phone)
        if name < root.name:
            root.left = self.insert(root.left, name, phone)
        elif name > root.name:
            root.right = self.insert(root.right, name, phone)
        else:
            root.phone = phone
        return root

    def search(self, root, name):
        if root is None or root.name == name:
            return root
        if name < root.name:
            return self.search(root.left, name)
        return self.search(root.right, name)

    def find_min(self, root):
        while root.left:
            root = root.left
        return root

    def delete(self, root, name):
        if root is None:
            return root
        if name < root.name:
            root.left = self.delete(root.left, name)
        elif name > root.name:
            root.right = self.delete(root.right, name)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            temp = self.find_min(root.right)
            root.name = temp.name
            root.phone = temp.phone
            root.right = self.delete(root.right, temp.name)
        return root

    def inorder(self, root, result=None):
        if result is None:
            result = []
        if root:
            self.inorder(root.left, result)
            result.append((root.name, root.phone))
            self.inorder(root.right, result)
        return result

# GUI APPLICATION

class BSTVisualizerApp:
    def __init__(self, root):
        self.directory = ContactDirectory()
        self.root = root
        self.root.title("BST Contact Directory")

        # Input Frame
        frame = tk.Frame(root)
        frame.pack()

        tk.Label(frame, text="Name").grid(row=0, column=0)
        self.name_entry = tk.Entry(frame)
        self.name_entry.grid(row=0, column=1)

        tk.Label(frame, text="Phone").grid(row=1, column=0)
        self.phone_entry = tk.Entry(frame)
        self.phone_entry.grid(row=1, column=1)

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack()

        tk.Button(btn_frame, text="Insert", command=self.insert).grid(row=0, column=0)
        tk.Button(btn_frame, text="Search", command=self.search).grid(row=0, column=1)
        tk.Button(btn_frame, text="Delete", command=self.delete).grid(row=0, column=2)
        tk.Button(btn_frame, text="Show All", command=self.show_all).grid(row=0, column=3)
        tk.Button(btn_frame, text="Benchmark", command=self.benchmark).grid(row=0, column=4)

        # Output box
        self.output = tk.Text(root, height=10, width=60)
        self.output.pack()

        # Canvas for BST
        self.canvas = tk.Canvas(root, width=600, height=300, bg="white")
        self.canvas.pack()
    
    def delete(self):
        name = self.name_entry.get()

        start = time.time()
        self.directory.root = self.directory.delete(self.directory.root, name)
        end = time.time()

        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, f"Deleted {name}\nTime: {end-start:.6f}s\n")
        self.show_all()

# operations

    def insert(self):
        name = self.name_entry.get()
        phone = self.phone_entry.get()

        start = time.time()
        self.directory.root = self.directory.insert(self.directory.root, name, phone)
        end = time.time()

        self.output.delete("1.0", tk.END)
        self.show_all()
        self.output.insert(tk.END, f"Inserted {name}\nTime: {end-start:.6f}s\n")


    def search(self):
        name = self.name_entry.get()

        start = time.time()
        node = self.directory.search(self.directory.root, name)
        end = time.time()

        self.output.delete("1.0", tk.END)
        if node:
            self.output.insert(tk.END, f"Found: {node.name} - {node.phone}\n")
        else:
            self.output.insert(tk.END, "Not found\n")
        self.output.insert(tk.END, f"Time: {end-start:.6f}s\n")



    def show_all(self):
        self.output.delete("1.0", tk.END)
        data = self.directory.inorder(self.directory.root)
        for name, phone in data:
            self.output.insert(tk.END, f"{name} - {phone}\n")

#benchmark

    def benchmark(self):
        import random
        import string

        self.directory.root = None
        N = 1000

        names = [''.join(random.choices(string.ascii_lowercase, k=5)) for _ in range(N)]
        phones = [''.join(random.choices(string.digits, k=10)) for _ in range(N)]

        start = time.time()
        for i in range(N):
            self.directory.root = self.directory.insert(self.directory.root, names[i], phones[i])
        insert_time = time.time() - start

        start = time.time()
        for name in names[:500]:
            self.directory.search(self.directory.root, name)
        search_time = time.time() - start

        start = time.time()
        for name in names[:200]:
            self.directory.root = self.directory.delete(self.directory.root, name)
        delete_time = time.time() - start

        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END,
            f"Benchmark Results\n"
            f"Insert: {insert_time:.4f}s\n"
            f"Search: {search_time:.4f}s\n"
            f"Delete: {delete_time:.4f}s\n"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = BSTVisualizerApp(root)
    root.mainloop()
