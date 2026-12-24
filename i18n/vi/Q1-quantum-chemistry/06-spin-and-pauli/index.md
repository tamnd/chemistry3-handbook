---
title: Spin và Pauli
source: content/Q1-quantum-chemistry/06-spin-and-pauli/index.md
source_hash: d4f53015
translator: agent:vi-2026-12
reviewed_by: ""
---

Lithium (liti) là một kim loại mềm đến mức dao cắt qua được. Vết cắt mới sáng như bạc (silver), và nó nhẹ đến mức nổi trên dầu (@fig:spi-opening-soft-lithium). Nó phản ứng với nước và với không khí, nên các phòng thí nghiệm giữ nó dưới lớp dầu. Ở đây ta chỉ xem nó trong ảnh.

::: figure fig:spi-opening-soft-lithium {fig=q1-06-opening-soft-lithium width=0.8}
Lithium trong một cái cốc đựng dầu parafin. Nó nhẹ hơn dầu nên nổi lên trên cùng.
:::

Nguyên tử lithium có ba electron. Nếu chỉ nhìn vào năng lượng, bạn sẽ đoán một nguyên tử khác hẳn. Trạng thái thấp nhất nằm sát hạt nhân, và đó là chỗ rẻ nhất cho một electron. Vậy hãy cho cả ba vào đó. Bạn sẽ được một nguyên tử nhỏ hơn nửa nguyên tử hydrogen. Muốn kéo một electron ra khỏi nó, bạn phải trả chừng 34 eV, cao hơn giá của mọi nguyên tử có thật. Những gì ta biết về lithium sẽ không còn lại gì.

Lithium thật nhường electron thứ ba với giá 5,39 eV, chưa đến một phần sáu giá ấy [@kramida2024]. Electron thứ ba đã không vào trong. Nó ở lại bên ngoài, trong một đám mây rộng, nơi ta dễ lấy nó đi (@fig:spi-three-views-lithium). Mọi điều bạn thấy được ở kim loại này, ánh sáng của vết cắt, độ mềm, cách nó phản ứng với nước, đều đến từ electron ở lại bên ngoài ấy.

::: figure fig:spi-three-views-lithium {fig=q1-06-three-views-lithium width=1}
Ba cách nhìn lithium. Miếng kim loại, nguyên tử với một đám mây nhỏ cho hai electron và một đám mây rộng cho electron thứ ba, và giá của ba electron ấy, đo được [@kramida2024].
:::

Ai cấm electron thứ ba vào trong? Có thể bạn nghĩ đến lực đẩy giữa các điện tích. Lực đẩy ấy có thật, và nó đã được tính trong con số 34 eV rồi. Trong P1, câu trả lời là một định luật tìm ra nhờ quan sát: một orbital chứa hai electron, và spin của chúng ngược nhau (@law:orb-spin-pair). Trong chương này bạn thấy điều gì đứng sau định luật ấy. Đó là một dấu trừ.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói thí nghiệm cho thấy gì về spin, và cho biết các xác suất khi ta xoay nam châm;
- viết một hàm cho hai electron mà không nói electron nào là electron nào;
- chỉ ra rằng hai electron trong cùng một trạng thái cho hàm bằng không;
- giải thích vì sao các electron cùng spin ở xa nhau, và điều đó làm gì với năng lượng của helium;
- viết một định thức Slater, và nói nó hứa điều gì, không hứa điều gì;
- dùng dấu ấy để giải thích vì sao bảng tuần hoàn có các hàng và vì sao hòn đá cứng.

## Bạn đã sẵn sàng chưa?

1. Một trạng thái là $\Psi = 0{,}6\,\psi_1 + 0{,}8\,\psi_2$, và hai hàm này đã chuẩn hoá và trực giao với nhau. Bạn đo năng lượng. Xác suất để được $E_1$ và $E_2$ là bao nhiêu?
2. Hàm thứ hai của một cái hộp phẳng có nút ở đâu, và ở mỗi phía nó mang dấu gì?
3. Hãy tính $\begin{vmatrix} 2 & 3 \\ 4 & 5 \end{vmatrix}$. Nếu bạn đổi chỗ hai hàng thì sao?
4. Một electron trong nguyên tử có bốn con số nào?

Đây là các câu trả lời. Câu 1: các xác suất là bình phương của các phần góp, 0,36 và 0,64 (Chương 3). Câu 2: nút nằm ở chính giữa, một phía mang dấu cộng và phía kia mang dấu trừ (Chương 2). Câu 3: $2 \times 5 - 3 \times 4 = -2$, và khi đổi chỗ hai hàng thì được $+2$ (@eq:eig-determinant trong F1). Hãy nhớ kĩ sự đổi dấu này. Câu 4: đó là $n$, $\ell$, $m_\ell$ và $m_s$ (@sec:orb-two-in-one trong P1).

## Dự đoán

Hai electron ở chung một cái hộp phẳng, một ở trạng thái thấp nhất và một ở trạng thái kế tiếp. Ta tưởng tượng rằng chúng không có điện tích, nên không gì đẩy chúng. Trường hợp thứ nhất, spin của chúng giống nhau. Trường hợp thứ hai, hai spin triệt tiêu nhau. Tính trung bình, hai electron ở gần nhau hơn trong trường hợp nào, hay spin không làm thay đổi gì? Hãy viết ra điều bạn đoán, kèm một lí do. @sec:room-without-a-push có các con số.
