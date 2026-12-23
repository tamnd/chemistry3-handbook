---
title: Tính gần đúng
source: content/F1-mathematics-for-chemists/12-approximation/index.md
source_hash: 274ef7a6
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:apx-first-month {fig=f1-12-first-month width=1}
Phần polonium còn lại trong 30 ngày đầu. Hai người đã tính nó. Một người dùng đường thẳng, người kia dùng hàm mũ. Về sau hai đường sẽ đi tiếp ra sao?
:::

Một nguồn polonium-210 nhỏ nằm trong một hộp thép khoá kín. Mỗi ngày nó mất nửa phần trăm số nguyên tử, vì chúng biến thành chì. Phải có người đặt mua nguồn mới cho kịp. Khi nào thì nguồn này hết?

Một người lấy thước kẻ. Mỗi ngày nửa phần trăm là một phần 200, nên sau $t$ ngày còn lại phần $1 - t/200$. Người kia lấy hàm mũ ở @sec:slo-exp. @fig:apx-first-month có cả hai đáp số cho tháng đầu. Sau 30 ngày, người thứ nhất nói 85,0 phần trăm và người thứ hai nói 86,0 phần trăm. Với việc đặt mua nguồn mới thì hai số ấy như nhau, mà thước kẻ thì nhanh hơn.

Vậy hãy dùng thước kẻ, và hỏi nó về 200 ngày. Khi ấy còn lại bao nhiêu? Hãy bỏ phiếu trước khi đọc tiếp:

1. Không còn gì. Hai trăm lần nửa phần trăm là toàn bộ, và thước kẻ nói thế.
2. Khoảng một phần tư. Chu kì bán rã là 138 ngày, mà 200 ngày thì gần bằng hai lần như thế.
3. Hơn một phần ba. Hai chu kì bán rã để lại một phần tư, và 200 ngày thì ít hơn hai chu kì.
4. Hơn một nửa. Nửa phần trăm ít đến mức gần như không đáng kể.

Câu thứ ba đúng: vẫn còn 37 phần trăm. Đường thẳng nói là không còn gì. Chẳng ai tính sai con số nào, và cũng không có ngày nào mà đường thẳng bỗng dưng hỏng. Nó đã sai một chút ngay từ giờ đầu tiên, và chút ấy lớn dần lên.

Phép tính gần đúng là một dụng cụ có phạm vi sử dụng. Các nhà hoá học dùng hàng chục phép như thế, và phần lớn có một cái tên ngắn: "bỏ qua $x$ vì nó nhỏ", "với dung dịch loãng", "liên kết là một lò xo". Những cái tên ấy không nói phạm vi rộng đến đâu. Nhỏ so với cái gì? Khi đó đáp số sai bao nhiêu? Chương này cho bạn các cách để tìm ra điều đó, trên giấy, trước khi bạn tin vào con số.

## Mục tiêu

Sau chương này bạn có thể:

- thay một đường cong bằng tiếp tuyến của nó, và nói được đi xa đến đâu thì còn dùng được;
- thêm số hạng tiếp theo khi tiếp tuyến chưa đủ tốt;
- đưa ra giới hạn của sai số mà không cần biết đáp số chính xác;
- quyết định được bỏ số hạng nào của một tổng, rồi kiểm tra lại sau đó;
- nói vì sao máy tính bỏ túi có thể mất sạch chữ số chỉ trong một phép trừ, và viết công thức ở dạng giữ được chúng.

## Bạn đã sẵn sàng chưa?

1. Độ dốc của $\mathrm{e}^{-kt}$ tại $t = 0$ là bao nhiêu? @sec:slo-exp có câu trả lời.
2. Độ dốc của $x^2/2$ là gì? @sec:slo-square có câu trả lời.
3. Một con số đáng lẽ là 0,80, và bạn tìm được 0,76. Bạn sai bao nhiêu phần trăm so với giá trị đúng?
4. Một dung dịch có $1{,}0\times10^{-3}$ mol/L $\ce{H3O+}$. pH của nó là bao nhiêu?
5. Một acid có $\mathrm{p}K_\mathrm{a} = 4{,}76$. $K_\mathrm{a}$ là bao nhiêu?

Các câu trả lời là $-k$; $x$; 5 phần trăm; 3,0; $1{,}7\times10^{-5}$.

## Dự đoán

Ở @sec:pro-short bạn đã gặp một công thức gần đúng cho acid yếu, $h \approx \sqrt{K_\mathrm{a}c}$. Nó bỏ qua chuyện một phần acid đã phân li. Bạn có hai cốc ethanoic acid (acetic acid). Một cốc đặc, 1 mol/L, và một cốc loãng, 0,0001 mol/L. Ở cốc nào công thức gần đúng cho kết quả sát sự thật hơn? Nhiều người nói "ở cốc loãng, vì ở đó cái gì cũng nhỏ". Hãy ghi lựa chọn của bạn và một câu nêu lí do. Mục 12.3 sẽ trở lại câu hỏi này.
