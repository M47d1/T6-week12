"""
Nama    : Zainul Majdi
NIM     : F1D02310028
Kelas   : IT - UNRAM
Tugas   : Tugas 6 — Visualisasi Data (Dashboard PySide6)
Dataset : Supermarket Sales (Kaggle)
"""

import sys
import os

# Menambahkan folder src ke system path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QTableWidget, QTableWidgetItem, 
                             QPushButton, QComboBox, QLabel, QHeaderView, QFileDialog, QMessageBox)
from PySide6.QtCore import Qt
from database import fetch_data_as_df
from widgets.chart_canvas import MplCanvas

class DashboardSupermarket(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Supermarket Sales Dashboard - Zainul Majdi")
        self.resize(1240, 850)

        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        self.layout = QVBoxLayout(main_widget)

        self.create_filter_bar()

        content_layout = QHBoxLayout()

        # Tabel Data
        self.table = QTableWidget()
        content_layout.addWidget(self.table, 4)

        # Visualisasi (Charts)
        chart_layout = QVBoxLayout()
        # Menyesuaikan ukuran dasar canvas
        self.canvas_bar = MplCanvas(self, width=5, height=4)
        self.canvas_pie = MplCanvas(self, width=5, height=4)
        
        chart_layout.addWidget(self.canvas_bar)
        chart_layout.addWidget(self.canvas_pie)
        content_layout.addLayout(chart_layout, 6)

        self.layout.addLayout(content_layout)

        self.refresh_data()

    def create_filter_bar(self):
        bar = QHBoxLayout()
        
        self.combo_branch = QComboBox()
        self.combo_branch.addItem("All Branches")
        self.combo_branch.currentTextChanged.connect(self.refresh_data)

        btn_refresh = QPushButton("Refresh Data")
        btn_refresh.clicked.connect(self.refresh_data)

        # Tombol diubah agar lebih jelas
        btn_export = QPushButton("Save Charts as Image")
        btn_export.clicked.connect(self.export_chart)

        bar.addWidget(QLabel("Filter Branch:"))
        bar.addWidget(self.combo_branch)
        bar.addStretch()
        bar.addWidget(btn_refresh)
        bar.addWidget(btn_export)
        self.layout.addLayout(bar)

    def refresh_data(self):
        self.df = fetch_data_as_df()
        if self.df.empty:
            return

        if self.combo_branch.count() <= 1:
            branches = sorted(self.df['Branch'].unique().tolist())
            self.combo_branch.addItems(branches)

        branch = self.combo_branch.currentText()
        display_df = self.df if branch == "All Branches" else self.df[self.df['Branch'] == branch]

        if display_df.empty:
            return

        self.table.setRowCount(len(display_df.head(100)))
        self.table.setColumnCount(len(display_df.columns))
        self.table.setHorizontalHeaderLabels(display_df.columns)
        
        preview_df = display_df.head(100)
        for i in range(len(preview_df)):
            for j in range(len(preview_df.columns)):
                self.table.setItem(i, j, QTableWidgetItem(str(preview_df.iloc[i, j])))

        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.update_plots(display_df)

    def update_plots(self, df):
        try:
            # 1. Bar Chart
            self.canvas_bar.ax.clear()
            sales_data = df.groupby('Product line')['Sales'].sum().sort_values()
            
            # Warna biru modern
            sales_data.plot(kind='barh', ax=self.canvas_bar.ax, color='#3498db', edgecolor='white')
            self.canvas_bar.ax.set_title("Total Sales by Product Line", fontsize=11, fontweight='bold')
            self.canvas_bar.ax.set_xlabel("Total Sales (USD)")
            self.canvas_bar.ax.set_ylabel("")
            
            # PERBAIKAN: Memberikan ruang di sisi kiri agar teks kategori tidak terpotong
            self.canvas_bar.fig.subplots_adjust(left=0.35, right=0.95, top=0.9, bottom=0.15)
            self.canvas_bar.draw()

            # 2. Pie Chart
            self.canvas_pie.ax.clear()
            cust_data = df['Customer type'].value_counts()
            
            colors = ['#2ecc71', '#e67e22']
            cust_data.plot(kind='pie', ax=self.canvas_pie.ax, autopct='%1.1f%%', 
                         startangle=90, colors=colors, wedgeprops={'edgecolor': 'white'})
            self.canvas_pie.ax.set_title("Customer Type Distribution", fontsize=11, fontweight='bold')
            self.canvas_pie.ax.set_ylabel("")
            
            self.canvas_pie.fig.tight_layout()
            self.canvas_pie.draw()
                
        except Exception as e:
            print(f"Gagal memperbarui grafik: {e}")

    def export_chart(self):
        # Meminta nama file untuk Chart Bar (Dialog SAVE)
        path_bar, _ = QFileDialog.getSaveFileName(self, "Save Bar Chart", "sales_by_product.png", "PNG Files (*.png)")
        
        if path_bar:
            self.canvas_bar.fig.savefig(path_bar, dpi=300)
            
            # Meminta nama file untuk Chart Pie
            path_pie, _ = QFileDialog.getSaveFileName(self, "Save Pie Chart", "customer_distribution.png", "PNG Files (*.png)")
            if path_pie:
                self.canvas_pie.fig.savefig(path_pie, dpi=300)
                QMessageBox.information(self, "Success", "Both charts have been saved successfully!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DashboardSupermarket()
    window.show()
    sys.exit(app.exec())