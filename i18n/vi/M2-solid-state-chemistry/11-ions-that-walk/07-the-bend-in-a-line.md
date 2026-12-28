---
title: Chỗ gãy trên một nét vẽ
source: content/M2-solid-state-chemistry/11-ions-that-walk/07-the-bend-in-a-line.md
source_hash: 202d8a00
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bài thực hành này cần một cây bút chì, một cây thước và một máy tính bỏ túi. Chúng tôi nghĩ nó mất 40 phút.

::: lab lab:hop-two-slopes (Chỗ gãy trên một nét vẽ) {kind=activity materials="paper 1 piece" kit=kitchen}

**Câu hỏi.** Chín con số cho biết một tinh thể sodium chloride dẫn điện tốt đến đâu. Ngọn đồi cho các ion của nó cao bao nhiêu, và tinh thể bẩn đến mức nào? Tôi nghĩ ngọn đồi cao ______ eV, và có ______ ion lạ trong một triệu.

Bạn cần một bản in của @fig:hop-lab-sheet. Các điểm là số bịa ra. Một chương trình đã tính chúng cho tinh thể này, rồi thêm vào những sai số nhỏ, như một dụng cụ thật vẫn có.

| $T$ (K) | $\kappa$ (S/m) | $T$ (K) | $\kappa$ (S/m) |
| --- | --- | --- | --- |
| 1050 | $4{,}4 \times 10^{-2}$ | 720 | $1{,}1 \times 10^{-4}$ |
| 1000 | $1{,}8 \times 10^{-2}$ | 650 | $3{,}5 \times 10^{-5}$ |
| 950 | $6{,}1 \times 10^{-3}$ | 600 | $1{,}1 \times 10^{-5}$ |
| 900 | $2{,}4 \times 10^{-3}$ | 550 | $2{,}8 \times 10^{-6}$ |
| 800 | $3{,}9 \times 10^{-4}$ | | |

1. Tính $1000/T$ cho mỗi nhiệt độ.
2. Nhân mỗi $\kappa$ với $T$ của nó, rồi lấy logarit cơ số mười. Vẽ các điểm.
3. Đặt thước dọc theo năm điểm ở phía lạnh, và kẻ một nét thẳng. Khi $1000/T$ tăng thêm 1 thì logarit giảm bao nhiêu?
4. Nhân con số ấy với 0,198, và bạn có năng lượng tính bằng eV.
5. Làm như thế với ba điểm nóng nhất.
6. Năng lượng nào trong hai năng lượng ấy là ngọn đồi? Trong năng lượng kia có gì?
7. Kéo dài hai nét thẳng cho đến khi chúng cắt nhau. Đọc $1000/T$ ở đó, và tính nhiệt độ.
8. Ở chỗ cắt nhau, nhiệt làm ra khoảng bằng số chỗ trống mà các ion lạ mang đến. Tính tỉ lệ của chúng bằng $22{,}2 \times \mathrm{e}^{-12300/T}$, như trong @lab:vac-dirt-or-heat. Đó là câu trả lời của bạn về các ion lạ.
:::

::: figure fig:hop-lab-sheet {fig=m2-11-lab-two-slopes width=1}
Tờ giấy cho bài thực hành. Điểm đầu và điểm cuối đã có sẵn.
:::

## So sánh {#sec:hop-sheet-compare}

*Các điểm.* Từ nóng đến lạnh, các logarit là 1,66; 1,26; 0,76; 0,33; −0,51; −1,10; −1,64; −2,18 và −2,81.

*Vì sao là 0,198?* Năng lượng là độ dốc nhân với $1000\,k_\mathrm{B}\ln 10$, và số này là 0,198 eV.

*Phía lạnh.* Nét thẳng giảm 4,02, và điều đó cho 0,80 eV. Ở đây các ion lạ định sẵn số chỗ trống. Vậy độ dốc là ngọn đồi và không có gì khác.

*Phía nóng.* Nét thẳng giảm khoảng 9,0, tức 1,79 eV. Trong đó có ngọn đồi và một nửa cái giá của một cặp chỗ trống. Chương trình đã dùng 1,86 eV. Con số của bạn cũng nên thấp hơn số ấy, vì điểm thứ ba đã ở gần chỗ gãy.

*Chỗ cắt nhau.* Nó nằm ở 1,15, tức 870 K. Tỉ lệ là $1{,}6 \times 10^{-5}$, vậy có 16 ion lạ trong một triệu. Chương trình đã có 20. Nếu đọc 1,13 hay 1,17, bạn được 21 hay 12. Ở đây, một câu trả lời sai không quá một thừa số hai đã là tốt.

Vậy một cây thước và chín con số nói cho bạn biết một tinh thể sạch đến đâu, chính xác đến vài phần triệu. Một cái cân sẽ không bao giờ thấy chúng.

## Bài thực hành này bỏ qua điều gì {#sec:hop-sheet-out}

*Muối ở 1050 K đã gần đến giới hạn của nó.* Nó nóng chảy ở 1074 K. Một điểm thứ mười sẽ thuộc về một chất lỏng.

*Khi lạnh, các ion lạ giữ lấy những chỗ trống.* Khi ấy còn ít chỗ trống được tự do đi lại hơn, và đồ thị thật lại dốc hơn ở phía bên phải (@sec:vac-two-slopes). Ai coi phần ấy là ngọn đồi sẽ được một con số quá lớn.

*Ion chloride cũng nhảy.* Khi nóng, chúng chở một phần dòng điện. Chương trình chỉ biết sodium.
