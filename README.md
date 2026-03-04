# HW1：網格地圖開發 & 策略顯示與價值評估

使用 Flask 開發的互動式 n×n 網格地圖應用程式，結合 Value Iteration 演算法，計算最佳策略與價值函數。

## Live Demo

### 網格互動
設定起點（綠色）、終點（紅色）、障礙物（藍色），點擊即可切換。

![Grid Demo](demo_grid.png)

### Value Iteration 結果
計算完成後顯示 Value Matrix 與 Policy Matrix（箭頭方向）。

![Result Demo](demo_result.png)

## 功能說明

### HW1-1：網格地圖開發

- **網格生成**：輸入 n（3–10），生成 n×n 的網格地圖
- **起點設定**：點擊空白格設定起點（綠色），再次點擊取消
- **終點設定**：點擊空白格設定終點（紅色），再次點擊取消
- **障礙物設定**：設定起點與終點後，點擊其他格子可切換障礙物（藍色）

### HW1-2：策略顯示與價值評估

- **Value Iteration**：使用折扣因子 γ=0.9，每步 reward=-1，終點 reward=0
- **Value Matrix**：顯示每個格子的收斂後價值
- **Policy Matrix**：顯示每個格子的最佳行動方向（↑↓←→），終點顯示 ★，障礙物顯示 ■

## 專案結構

```
├── app.py                  # Flask 後端 + Value Iteration 演算法
├── templates/
│   └── index.html          # 前端頁面（互動式網格 + 結果顯示）
├── static/
│   └── style.css           # 頁面樣式
└── README.md
```

## 安裝與執行

### 環境需求

- Python 3.x
- Flask
- NumPy

### 安裝套件

```bash
pip install flask numpy
```

### 啟動應用

```bash
python app.py
```

開啟瀏覽器前往 http://localhost:5000

## 操作步驟

1. 輸入 n 值（3–10），點擊 **Generate Square** 產生網格
2. 點擊格子設定**起點**（綠色）和**終點**（紅色）
3. 點擊其他格子新增/移除**障礙物**（藍色）
4. 點擊 **Solve (Value Iteration)** 計算結果
5. 查看下方的 **Value Matrix** 和 **Policy Matrix**

## 技術細節

| 項目 | 說明 |
|------|------|
| 框架 | Flask |
| 演算法 | Value Iteration |
| 折扣因子 γ | 0.9 |
| 收斂門檻 | 1e-4 |
| 動作空間 | 上、下、左、右 |
| 邊界/障礙處理 | 原地不動 |
