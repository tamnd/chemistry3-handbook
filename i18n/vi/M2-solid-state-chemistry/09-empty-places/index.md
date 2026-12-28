---
title: Cái gì còn thiếu
source: content/M2-solid-state-chemistry/09-empty-places/index.md
source_hash: d74032f4
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người cãi nhau. Một người nuôi tinh thể, và nói: "Nếu đủ kiên nhẫn, tôi nuôi được một tinh thể không có lấy một khuyết tật." Người kia đã đọc về entropy, và nói: "Định luật thứ hai cấm điều đó." *Ai đúng?*

::: figure fig:vac-opening {fig=m2-09-opening-two-people-argue width=1}
Hai câu nói về một tinh thể. Bạn sẽ kí tên dưới câu nào?
:::

Cho đến giờ, tập này vẽ các tinh thể như thể ion nào cũng đã đọc bản vẽ. Mọi ô mạng đều đầy, và ô nào cũng như ô nào. Từ những hình vẽ ấy, bạn tính được khối lượng riêng, một cạnh và một giản đồ tia X, và các con số đúng đến ba hay bốn chữ số.

Thế mà một tinh thể muối thật lại có những chỗ trống. Ở gần 1000 K, cứ mười nghìn chỗ dành cho sodium thì khoảng một chỗ không có ion nào. Chuyện này không phải do làm ẩu. Tinh thể *muốn* có những khuyết tật ấy, và chương này cho thấy vì sao. Trong muối ở bếp nhà bạn cũng có chỗ trống, và ở đó chúng có một lí do khác: chất bẩn.

Mười nghìn chỗ mới có một khuyết tật, nghe như chẳng đáng gì. Nhưng ion sodium chỉ đi được qua muối nóng nhờ các chỗ trống, và electron nằm trong chỗ trống làm một tinh thể trong suốt hoá vàng. Muốn hiểu phần lớn những gì một chất rắn *làm*, hãy nhìn vào cái còn thiếu.

::: figure fig:vac-three-views {fig=m2-09-three-views-a-vacancy width=1}
Một ion bị thiếu, nhìn từ ba phía. Với mắt là một tinh thể màu vàng. Với các ion là một chỗ trống, và một electron đã dọn vào ở. Trên giấy là một kí hiệu có ba phần. Hôm nay nó còn là một câu đố, và sau Mục 9.5 bạn đọc được trọn nó.
:::

Chương này kể khuyết tật là gì, có bao nhiêu, và người ta thấy gì ở chúng. Nó không kể cách nuôi hay cách nhuộm màu một tinh thể.

## Mục tiêu

Sau chương này bạn có thể:

- tìm ra bốn loại khuyết tật điểm trong một hình vẽ, và gọi tên chúng;
- viết một khuyết tật bằng kí hiệu của nó, và kiểm tra một phương trình có khuyết tật qua ba bước;
- dẫn ra tỉ lệ chỗ trống trong một tinh thể tinh khiết, và tính nó ở nhiệt độ bất kì;
- nói từ nhiệt độ nào trở lên thì khuyết tật của chính tinh thể thắng các ion lạ;
- phân biệt hai loại khuyết tật bằng một cái cân;
- nói vì sao một loại muối trong suốt có thể hoá vàng, tím hay xanh lam.

## Bạn đã sẵn sàng chưa?

1. Bạn có bốn cái hộp, mỗi hộp một quả bóng, và lấy bóng ra khỏi hai hộp. Có bao nhiêu cách chọn hai hộp ấy?
2. $\mathrm{e}^{-20}$ lớn vào khoảng nào? Và $\mathrm{e}^{-a/T}$ thay đổi ra sao khi $T$ tăng?
3. Một tinh thể có 100 ion $\ce{Na+}$ và 98 ion $\ce{Cl-}$. Điện tích của nó là bao nhiêu?
4. Trong một tinh thể muối, một ion sodium có bao nhiêu hàng xóm, và chúng thuộc loại nào?

Đây là các câu trả lời. Câu 1: có $4!/(2!\,2!) = 6$ cách (@eq:thr-ways). Câu 2: đó là $2 \times 10^{-9}$, và $\mathrm{e}^{-a/T}$ tăng theo $T$, vì số mũ tiến lại gần 0 (@eq:bol-factor). Câu 3: $+2$. Câu 4: có sáu ion chloride, tất cả ở cùng một khoảng cách (@sec:brg-a-box-that-repeats).

Nếu câu 1 làm bạn mất nhiều thời gian, hãy xem lại @sec:why-four-particles. Cả chương này sống nhờ một phép đếm như thế.

## Dự đoán

Bạn lấy một ion sodium ra khỏi một tinh thể muối và đặt nó lên bề mặt. *Chỗ trống* có điện tích nào?

1. $+1$, vì ở đó từng có một ion dương.
2. 0, vì ở đó chẳng có gì.
3. $-1$.

Hãy viết dự đoán của bạn ra, kèm một lí do. Câu trả lời ở @sec:vac-signs.
