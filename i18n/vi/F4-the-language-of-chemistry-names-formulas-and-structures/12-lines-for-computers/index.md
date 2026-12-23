---
title: Dòng chữ cho máy tính
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/index.md
source_hash: 75cd9673
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:smi-opening {fig=f4-12-opening-phone width=1}
Một dòng của caffeine được đọc qua điện thoại. Ở trên là những kí tự đã đọc đến lúc ấy, phần mới có màu đen. Ở dưới là tờ giấy của người bạn đang nghe.
:::

Bạn đang nói chuyện điện thoại. Ở đầu kia, một người bạn ngồi với bút chì và một tờ giấy, và bạn muốn bạn ấy vẽ caffeine. Bạn được nói chữ cái, chữ số và các từ *bằng*, *mở*, *đóng*. Bạn không được nói *trái*, *lên* hay *vòng*, và không được nói tên chất.

Thế là bạn đọc: C, N, một, C, bằng, N, C, hai, bằng, C, một, C, mở, bằng, O, đóng, N, mở, C, mở, bằng, O, đóng, N, hai, C, đóng, C.

Tất cả là 28 từ. @fig:smi-opening cho thấy tờ giấy của bạn ấy ở bốn thời điểm. Cuối cùng, cả 14 nguyên tử khác hydrogen đều có mặt, với mọi liên kết giữa chúng, còn các hydrogen thì suy ra được như ở Chương 5. Bạn ấy không lần nào phải hỏi đặt cái gì vào đâu. Hình của bạn ấy có thể xoay hay gập khác hình của bạn, nhưng đó vẫn là caffeine chứ không phải chất nào khác.

Viết ra giấy, lời nhắn của bạn là thế này:

```text
CN1C=NC2=C1C(=O)N(C(=O)N2C)C
```

Máy tính cũng là một người bạn kiểu ấy. Nó khó mà hiểu một hình vẽ trên giấy, nhưng đọc từng kí tự một thì bao nhiêu cũng không mệt. Vì vậy các bộ sưu tập phân tử lớn lưu mỗi phân tử thành một dòng. Năm 2025, bộ sưu tập PubChem có 119 triệu hợp chất khác nhau [@kim2025], và trên trang của chất nào bạn cũng tìm được một dòng như thế.

Mới nhìn, dòng ấy giống một mật khẩu: thứ để chép cho đúng chứ không phải để hiểu. Vậy mà bạn của bạn đã hiểu. Làm sao một chuỗi chữ nằm thẳng băng lại chứa được một phân tử có hai vòng? Và một người khác nhìn cùng hình vẽ ấy có viết ra cùng dòng ấy không?

## Mục tiêu

Sau chương này bạn có thể:

- viết một dòng cho mỗi phân tử của các Chương 5 đến 10, và vẽ phân tử từ dòng của nó;
- ghi vào dòng tay của một tâm và hai phía của một liên kết đôi;
- nói mỗi lớp của một InChI cho biết thêm điều gì;
- dùng InChIKey để so hai nguồn, và thử chữ số cuối của một số CAS;
- kể được những chất mà một mã như thế là chưa đủ.

## Bạn đã sẵn sàng chưa?

Bạn cần khung phân tử của Chương 5. Mục 12.4 còn cần nét nêm của Chương 6 và các chữ cái của Chương 11.

1. Một khung phân tử có một đỉnh nơi hai liên kết đơn gặp nhau, và ở đó không ghi chữ nào. Đó là nguyên tử gì, và nó mang mấy hydrogen?
2. Trong phần lớn các phân tử, carbon, nitơ và oxygen có mấy liên kết?
3. Oxygen của ethanol mang mấy hydrogen, và oxygen của dimethyl ether mang mấy?
4. Một vòng sáu carbon với sáu liên kết đơn khác một vòng benzene ở điểm nào?

Đáp án: carbon, với hai hydrogen; bốn, ba và hai; một và không; ở cyclohexane mỗi carbon có hai hydrogen, còn ở benzene có một.

## Dự đoán

Sắp tới bạn sẽ viết ethanol là `CCO`. Ba chữ cái ấy là hai carbon và một oxygen của nó. Có thể viết bao nhiêu dòng khác nhau cho ethanol mà dòng nào cũng đúng: một, hai hay bốn? Hãy ghi câu trả lời trước khi đọc Mục 12.2.
