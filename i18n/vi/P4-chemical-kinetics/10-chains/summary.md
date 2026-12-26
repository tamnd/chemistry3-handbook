---
title: Tóm tắt
source: content/P4-chemical-kinetics/10-chains/summary.md
source_hash: cf31033a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bảng số mà không ai giải thích được, năm giai đoạn giải thích nó, và một chữ cái quyết định giữa đứng yên và tăng vọt. @fig:whl-summary có tất cả những điều đó trên một trang.

::: figure fig:whl-summary {fig=p4-10-summary-chain-kinetics width=1}
Một dây chuyền trên một trang. Khởi đầu mang hạt mang đến, vòng quay tạo ra sản phẩm, phanh quay ngược lại, kết thúc lấy hạt mang đi, và một nhánh làm ra thêm hạt mang.
:::

- *Định luật.* Hydrogen và bromine tuân theo $r = k[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}$ lúc đầu, rồi sản phẩm chia tốc độ ra (@law:whl-1907). Thêm bromine thì phanh này lỏng ra.
- *Bánh xe.* Một nguyên tử bromine tạo ra một nguyên tử hydrogen, và nguyên tử này lại tạo ra một nguyên tử bromine. Một vòng cho hai phân tử sản phẩm, và hạt mang vẫn còn đó. Hãy đếm hạt mang để gọi tên một giai đoạn.
- *Phép suy ra.* Hai nguyên tử ẩn, hai bản cân đối. Dấu căn đến từ khởi đầu và kết thúc theo cặp. Cái tổng ở dưới vạch phân số đến từ sự lựa chọn của nguyên tử hydrogen (@der:whl-1907).
- *Các hằng số.* Số 10 là tỉ số của hai hằng số tốc độ. Con số 175 kJ/mol là nửa liên kết cộng một rào năng lượng.
- *Độ dài.* Độ dài dây chuyền là số vòng cho mỗi lần khởi đầu, khoảng hai trăm vào năm 1907. Khi kết thúc theo cặp thì tốc độ tỉ lệ với căn bậc hai của ánh sáng, và đèn sáng hơn cho dây chuyền ngắn hơn (@law:whl-square-root-of-light).
- *Phanh.* Một lượng rất nhỏ chất ức chế là đủ, vì mỗi hạt mang mà nó lấy đi làm mất cả một dây chuyền. Nó bị dùng hết, nên phản ứng chờ rồi mới chạy. Thời gian chờ đếm các lần khởi đầu.
- *Nhánh.* Nếu các nhánh thắng các lần kết thúc thì không còn mức nào, và số hạt mang tăng vọt (@law:whl-growth). Ranh giới là ở $\varphi$ = 0.
- *Bài thí nghiệm.* Các bảng số năm 1907 cho các bậc, cái phanh và con số 175. Chúng không cho các giai đoạn (@lab:whl-the-tables-of-1907).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $r = \frac{k[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}}{1 + [\mathrm{HBr}]/(10[\mathrm{Br_2}])}$ | @eq:whl-1907 | thể khí, trong bóng tối, khoảng 225 đến 301 °C |
| $k = k_2(k_1/k_{-1})^{1/2}$ | @eq:whl-constants | năm giai đoạn, cả hai nguyên tử ở trạng thái dừng |
| $N_\mathrm{c} = r/r_\mathrm{i}$ | @eq:whl-chain-length | trạng thái dừng |
| $r \propto \sqrt{I}$ | @eq:whl-root-light | ánh sáng khởi đầu, và hai hạt mang làm nên một lần kết thúc |
| $t_\mathrm{wait} = [\mathrm{In}]_0/(2r_\mathrm{i})$ | @eq:whl-wait | hai hạt mang cho một lần khởi đầu, một phân tử chất ức chế cho mỗi hạt mang |
| $n = \frac{\sigma}{\varphi}(e^{\varphi t} - 1)$ | @eq:whl-growth | $\varphi$ và $\sigma$ không đổi, nên không lâu |

Dòng đầu được tìm ra từ các phép đo. Dòng thứ hai đến dòng thứ năm suy ra từ một danh sách giai đoạn, và chúng tốt đến đâu là tuỳ danh sách ấy. Dòng cuối là một mô hình, và trong một chất khí thật, hai con số của nó thay đổi trong khi phản ứng chạy.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $a$, $b$, $x$ | hydrogen và bromine lúc đầu, và phần đã phản ứng, tính bằng mol trong 22,42 L | @sec:the-strange-law |
| $k_1$, $k_{-1}$ | hằng số của khởi đầu và của kết thúc, với một hạt thứ ba M | @sec:the-wheel |
| $k_2$, $k_3$, $k_{-2}$ | hằng số của vòng quay và của phanh, L/(mol s) | @sec:the-wheel |
| $K$ | hằng số cân bằng của $\ce{Br2 <=> 2Br}$, mol/L | @sec:the-steady-state-solves-it |
| $N_\mathrm{c}$ | độ dài dây chuyền, không có đơn vị | @sec:turns-for-each-start |
| $r_\mathrm{i}$ | tốc độ của các lần khởi đầu, mol/(L s) | @sec:turns-for-each-start |
| $I$, $k_\mathrm{e}$ | ánh sáng bị nuốt, mol/(L s), và hằng số của kết thúc | @sec:turns-for-each-start |
| $t_\mathrm{wait}$ | thời gian chờ, s | @sec:brakes |
| $\sigma$ | số hạt mang mà các lần khởi đầu cho trong một đơn vị thời gian | @sec:a-chain-that-branches |
| $\varphi$ | số nhánh trừ số lần kết thúc, cho một hạt mang trong một đơn vị thời gian | @sec:a-chain-that-branches |
| $\beta$, $\omega$, $\tau$ | nhánh, kết thúc ở thành bình và kết thúc với một hạt khác trong mô hình | @sec:a-chain-that-branches |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời chúng, một ngày sau hôm nay. Câu nào không nhớ ra thì đọc lại mục ghi trong ngoặc.

1. Làm sao một sản phẩm có thể làm chậm một phản ứng không chạy ngược? (@sec:the-wheel)
2. Căn bậc hai của bromine đến từ đâu, và cái tổng ở dưới vạch phân số đến từ đâu? (@sec:the-steady-state-solves-it)
3. Ánh sáng gấp bốn: phản ứng nhanh gấp bao nhiêu lần, và các dây chuyền dài bao nhiêu? (@sec:turns-for-each-start)
4. Vì sao một lượng rất nhỏ là đủ để giữ yên một dây chuyền, và vì sao nó hết tác dụng gần như cùng một lúc? (@sec:brakes)
5. Hai dây chuyền có $\varphi$ = −0,1 và +0,1. Sớm nhất là khi nào bạn phân biệt được chúng? (@sec:a-chain-that-branches)
6. Các con số năm 1907 chứng minh điều gì, và để ngỏ điều gì? (@sec:the-tables-of-1907)
