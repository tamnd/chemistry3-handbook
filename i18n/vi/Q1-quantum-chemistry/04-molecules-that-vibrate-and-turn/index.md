---
title: Phân tử dao động và quay
source: content/Q1-quantum-chemistry/04-molecules-that-vibrate-and-turn/index.md
source_hash: 9faf3f56
translator: agent:vi-2026-12
reviewed_by: ""
---

Hydrogen đông đặc ở 14 K, tức là âm 259 °C [@wikipediasolidhydrogen2026]. Hãy nghĩ đến một giọt hydrogen đã đông lại trong một cái cốc thuỷ tinh nhỏ, và một nhiệt kế cứ tiếp tục hạ xuống: 10 K, 4 K, 1 K. Bạn lấy nhiệt đi, rồi lấy thêm nữa, cho đến khi không còn gì để lấy. Lúc này các phân tử trong giọt ấy làm gì?

Chúng vẫn rung. Trong mỗi phân tử $\ce{H2}$, hai hạt nhân vẫn chuyển động so với nhau. Nếu bạn đo được khoảng cách giữa chúng ở nhiều phân tử, bạn sẽ không được một con số duy nhất. Bạn sẽ được một đám mây các con số quanh 75 pm, với độ trải 9 pm. Đó là 12 phần trăm độ dài liên kết (@fig:vib-opening-cold-crystal).

::: figure fig:vib-opening-cold-crystal {fig=q1-04-opening-cold-crystal width=1}
Một giọt hydrogen đông đặc ở gần nhiệt độ thấp nhất có thể có. Nhiệt kế không còn gì để chỉ nữa, vậy mà trong mỗi phân tử, khoảng cách giữa hai hạt nhân vẫn không phải là một con số duy nhất. Đây là hình vẽ, không phải ảnh chụp.
:::

Đây không phải là một hiệu ứng nhỏ đến mức phải có dụng cụ tinh vi mới thấy. Chuyển động còn lại ấy có năng lượng 26 kJ cho mỗi mol. Đổi sang nhiệt độ, đó là phần năng lượng mà một phân tử có ở ba nghìn kelvin. Thế mà giọt hydrogen lạnh đến mức không thể lạnh hơn, và không ai lấy được 26 kJ ấy ra.

Chuyển động này từ đâu ra, và vì sao không ai lấy nó đi được? Bạn đã có đủ công cụ để trả lời. Chương 2 cho bạn phương trình sóng, và Chương 3 cho bạn cái giá của một vị trí xác định. Cho đến nay bạn dùng chúng cho electron. Trong chương này, các hạt là những *hạt nhân*. Chúng nặng hơn hàng nghìn lần, và vẫn phương trình ấy đúng cho chúng.

Bạn sẽ dựng hai cái thang. Một cái dành cho dao động của liên kết, và các bước của nó bằng nhau. Cái kia dành cho chuyển động quay của phân tử, và các bước của nó lớn dần. Ở cuối chương, bạn cầm trong tay một danh sách tám con số in sẵn từ một phép đo bằng sóng vô tuyến, và từ đó bạn đọc ra liên kết trong carbon monoxide (cacbon monoxit) dài bao nhiêu, chính xác đến một phần nghìn.

## Mục tiêu

Học xong chương này, bạn có thể:

- chỉ ra rằng một hình chuông là nghiệm của phương trình sóng cho lò xo, và từ đó dựng tất cả các mức còn lại;
- nói vì sao mức thấp nhất của một liên kết không nằm ở số không, và ở trạng thái lạnh nhất thì liên kết trải rộng bao nhiêu;
- đọc hằng số lực từ một vạch của phổ, và sửa nó bằng vạch thứ hai;
- nói đồng vị nặng hơn làm thay đổi điều gì trong phân tử, và điều gì vẫn giữ nguyên;
- dựng các mức của một phân tử quay và đếm số trạng thái của mỗi mức;
- đọc độ dài của một liên kết từ những bước bằng nhau trong phổ.

## Bạn đã sẵn sàng chưa?

1. Một vật 0,10 kg treo vào một lò xo. Cứ dài thêm một mét thì lò xo kéo lại 40 N. Một lượt dao động mất bao lâu?
2. Một electron ở trong cái giếng có tường mềm. Ở trong tường, nơi $E$ nhỏ hơn $V$, hàm sóng của nó làm gì?
3. Vị trí của một hạt có độ trải $\Delta x$. Độ trải nhỏ nhất mà động lượng của nó có thể có là bao nhiêu?
4. Một chất khí hấp thụ ánh sáng hồng ngoại có bước sóng 3,46 µm. Năng lượng của một photon là bao nhiêu electronvolt?

Đây là câu trả lời. Ở câu 1, thời gian là $2\pi\sqrt{m/k} = 0{,}31$ s. Nếu bạn chưa gặp căn bậc hai này, F1 có nó (@der:eig-co2 và những dòng sau đó). Ở câu 2, hàm cong ra xa trục và hạ dần về không. Ở câu 3, đó là $\hbar/(2\Delta x)$, từ Chương 3. Ở câu 4, đó là 0,358 eV (@eq:lin-photon trong P1). Chất khí ấy là hydrogen chloride (hiđro clorua), và bạn sẽ gặp lại photon này.

## Dự đoán

Bạn thay cả hai nguyên tử H trong $\ce{H2}$ bằng hydrogen nặng D. Bây giờ bạn phá các phân tử ra, một lần với $\ce{H2}$ và một lần với $\ce{D2}$. $\ce{D2}$ cần nhiều năng lượng hơn, ít hơn, hay bằng nhau? Còn điểm thấp nhất của đường cong năng lượng thì sâu hơn, cao hơn, hay vẫn ở chỗ cũ? Hãy viết ra cả hai câu trả lời. @sec:vib-isotopes sẽ trở lại với chúng.
