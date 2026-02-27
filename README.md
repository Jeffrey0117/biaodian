# 標點 Biaodian

**零依賴、純規則的中文標點符號自動恢復工具**

專為 ASR（語音辨識）輸出設計，將無標點的中文文本轉換為有標點的可讀文本。

```python
from biaodian import add_punctuation

text = "我跟你說啊這個東西真的很厲害你不信的話你自己試試看"
result = add_punctuation(text)
# 輸出: "我跟你說啊，這個東西真的很厲害，你不信的話，你自己試試看。"
```

## 為什麼選擇 Biaodian？

### 與深度學習方案的比較

| | 深度學習方案 | Biaodian |
|---|---|---|
| **依賴** | PyTorch/TensorFlow | 只需 `re` (Python 內建) |
| **模型大小** | 200MB ~ 2GB | **5KB** |
| **速度** | 需要 GPU 推理 | **即時處理** |
| **可解釋性** | 黑盒模型 | **每條規則都看得懂** |
| **可調整** | 需要重新訓練 | **改詞表即可** |
| **離線使用** | 需要下載模型 | **開箱即用** |

### 現有方案

| 項目 | 方式 | 問題 |
|------|------|------|
| [FunASR ct-punc](https://github.com/modelscope/FunASR) | Transformer | 需要 500MB+ 模型 |
| [punctuator](https://pypi.org/project/punctuator/) | RNN + Attention | 英文為主 |
| [BERT-CNN-RNN](https://github.com/yuboona/Chinese-Punctuation-Restoration-with-Bert-CNN-RNN) | BERT | 需要 GPU |

**Biaodian 是目前唯一的純規則中文標點恢復方案。**

## 安裝

```bash
pip install biaodian
```

或直接複製 `biaodian.py` 到你的專案。

## 快速開始

### Python API

```python
from biaodian import add_punctuation, add_punctuation_batch

# 單句處理
result = add_punctuation("我跟你說啊這個東西真的很厲害")
# "我跟你說啊，這個東西真的很厲害。"

# 批量處理
results = add_punctuation_batch([
    "這個工具完全免費",
    "你看這樣是不是比較好"
])

# 疑問句自動識別
result = add_punctuation("你知道這是什麼嗎")
# "你知道這是什麼嗎？"
```

### 命令列

```bash
# 直接處理
python -m biaodian "我跟你說啊這個東西真的很厲害"

# 互動模式
python -m biaodian
```

### 擴展規則

```python
from biaodian import add_particle, add_sentence_starter, add_question_word

# 添加語氣詞（後面會加逗號）
add_particle("耶")

# 添加連接詞（前面會加逗號）
add_sentence_starter("結果")

# 添加疑問詞（句子會變問句）
add_question_word("難道")
```

## 規則系統

Biaodian 使用四種規則類型：

### 1. 語氣詞 → 後面加逗號
```
嘛、啦、呀、囉、啊、喔、嗯、呃...
```

### 2. 連接詞 → 前面加逗號
```
然後、但是、所以、雖然、其實、首先、另外...
我就、你也、他才、她都...（主詞+副詞組合）
```

### 3. 結構性斷句
```
當...的時候 → 後面加逗號
如果...的話 → 後面加逗號
每當、每次、每回 → 前面加逗號
```

### 4. 句末標點
```
含疑問詞（什麼、怎麼、為什麼...）→ 加問號
其他 → 加句號
```

完整規則文檔：[RULES.md](docs/RULES.md)

## 效果展示

| 輸入 | 輸出 |
|------|------|
| 我跟你說啊這個東西真的很厲害 | 我跟你說啊，這個東西真的很厲害。 |
| 這個工具完全免費但是有每天一萬字的額度 | 這個工具完全免費，但是有每天一萬字的額度。 |
| 你看這樣是不是比較好如果不行的話我們再改 | 你看這樣是不是比較好，如果不行的話，我們再改？ |
| 每當我想起你的時候心裡就會難過 | 每當我想起你的時候，心裡就會難過。 |

## 路線圖

### Phase 1: 核心功能 ✅
- [x] 規則式標點恢復
- [x] 繁簡體中文支援
- [x] Python API
- [x] 命令列工具

### Phase 2: 規則擴展平台
- [ ] Web 介面：即時測試標點效果
- [ ] 規則編輯器：視覺化添加/修改規則
- [ ] 統計面板：顯示各規則的觸發頻率

### Phase 3: 語料學習系統
- [ ] 小說爬蟲：自動爬取小說網站
- [ ] 模式提取：統計「詞+標點」出現頻率
- [ ] 人工審核：候選規則審核介面
- [ ] 自動更新：通過審核的規則自動加入詞表

```
┌─────────────────────────────────────────────────────────┐
│                  標點規則訓練系統                        │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  爬蟲模組          Web 介面           規則引擎          │
│  ┌───────────┐    ┌───────────┐     ┌───────────┐      │
│  │ 小說網站   │───▶│ 標註介面   │────▶│ biaodian  │     │
│  │ 起點/晉江  │    │ 審核規則   │     │   .py     │     │
│  │ ...       │    │ 統計分析   │     │           │     │
│  └───────────┘    └───────────┘     └───────────┘      │
│                                                         │
│  流程：                                                 │
│  爬小說 → 提取「詞+標點」模式 → 人工審核 → 加入規則     │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Phase 4: 進階功能
- [ ] 引號配對：識別對話，自動加引號
- [ ] 頓號處理：列舉項目間用頓號
- [ ] 分號處理：並列長句用分號
- [ ] 自訂規則檔：支援 JSON/YAML 格式載入

## 應用場景

- **語音辨識後處理**：ASR 輸出通常沒有標點
- **字幕生成**：自動為字幕添加標點
- **文本清理**：處理沒有標點的舊文檔
- **輸入法優化**：語音輸入後自動加標點

## 誰在用

| 專案 | 說明 |
|------|------|
| [**Sherpa_ASR**](https://github.com/Jeffrey0117/Sherpa_ASR) | 離線中文語音辨識服務器，內建 punctuation.py |
| [**ClaudeBot**](https://github.com/Jeffrey0117/ClaudeBot) | Telegram AI 指揮中心，語音辨識後處理用 biaodian 加標點 |

## 參考資料

- [GB/T 15834-2011 標點符號用法](https://zh.wikipedia.org/wiki/標點符號用法) - 中國國家標準
- [W3C CLREQ 中文排版需求](https://w3c.github.io/clreq/) - 標點符號章節
- [教育部重訂標點符號手冊](https://language.moe.gov.tw/001/Upload/FILES/SITE_CONTENT/M0001/HAU/haushou.htm) - 台灣標準

## 貢獻

歡迎貢獻新的標點規則！

1. Fork 這個專案
2. 在 `biaodian.py` 的對應詞表中添加新詞
3. 在 `tests/` 中添加測試用例
4. 提交 Pull Request

## 授權

MIT License

---

**標點** - 讓文字呼吸。
