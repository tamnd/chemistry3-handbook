---
title: Những nhiễu loạn nhỏ
source: content/Q1-quantum-chemistry/09-small-disturbances/index.md
source_hash: 29c7713b
translator: agent:vi-2026-12
reviewed_by: ""
---

Vào một ngày đông khô ráo, một đứa trẻ cọ quả bóng bay vào tóc mình. Rồi quả bóng hạ xuống trên mấy mẩu giấy vụn ở mặt bàn. Không ai chạm vào giấy, cũng không ai truyền điện tích cho nó. Các mẩu giấy cựa mình, đứng dựng lên rồi nhảy.

::: figure fig:nud-opening {fig=q1-09-opening-paper-that-jumps width=1}
Một quả bóng bay đã được cọ xát ở phía trên mấy mẩu giấy. Quả bóng có điện tích, giấy thì không, thế mà các mẩu giấy vẫn nhảy. Trang này không có bước nào để làm việc đó: bài thực hành cùng khung an toàn của nó ở Tập S13, @lab:ray-paper-jumps.
:::

Giấy được làm từ nguyên tử, và mỗi nguyên tử có bao nhiêu điện âm thì có bấy nhiêu điện dương. Vậy hãy nghĩ đến trường hợp nhỏ nhất. Một nguyên tử hydrogen (hiđro), tròn, có một electron và một proton, đến gần quả bóng. Nó làm gì?

1. Không làm gì. Nhìn từ ngoài nó không có điện tích, nên quả bóng chẳng có gì để kéo.
2. Quả bóng giật electron ra khỏi nguyên tử, hoặc không giật được. Ở giữa không có gì khác.
3. Đám mây của electron nhường một chút, và hạt nhân nhường một chút về phía kia. Bây giờ nguyên tử có hai đầu.

Ở Tập P1 bạn đã gặp những đám mây biết nghiêng, và ở đó câu trả lời là một hình vẽ (@sec:clouds-that-lean). Bây giờ bạn có thể hỏi một con số. Trong một trường đã cho, đám mây của hydrogen nhường *bao xa*? Trong đó có bao nhiêu năng lượng? Và vì sao một thứ không có điện tích lại bị kéo?

Có một chỗ khó. Nguyên tử hydrogen có công thức cho các mức của nó, và Chương 5 đã tìm ra công thức ấy. Một nguyên tử trong trường thì không có. Gần như mọi câu hỏi đáng hỏi đều như thế. Bạn giải được một bài toán đơn giản: cái hộp có sàn phẳng, một electron và một proton, hai electron không đẩy nhau. Bài toán thật là bài toán đơn giản *và thêm một chút nữa*. Bạn có phải bắt đầu lại từ con số không?

Không phải. Chương này nói về nghệ thuật giữ lấy cái mình đã có. Bạn lấy đáp án cũ rồi hỏi cái chút thêm kia làm gì với nó. Phỏng đoán thứ nhất tốn của bạn một phép lấy trung bình. Phỏng đoán thứ hai tốn một phân số có khoảng chênh ở mẫu số. Với hai thứ ấy, bạn sẽ tính được một nguyên tử mềm đến đâu, và vì sao trong một trường, một vạch của hydrogen thành nhiều vạch. Bạn sẽ tính năng lượng ion hoá của helium (heli) bằng ba số hạng và một cây bút chì. Ở cuối chương, bạn sẽ bắt gặp phương pháp này thất bại, hai lần, và bạn sẽ biết dấu hiệu báo trước.

::: figure fig:nud-three-views {fig=q1-09-three-views-field width=1}
Một nhiễu loạn qua ba góc nhìn. Các mẩu giấy đi về phía quả bóng. Trong mỗi nguyên tử, đám mây đã dời một chút so với hạt nhân. Trên trang giấy, một mức đã xuống thấp hơn, và quãng xuống là một bình phương.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính thay đổi thứ nhất của một năng lượng dưới dạng trung bình trong trạng thái *cũ*, và nói được khi nào nó bằng 0;
- tính thay đổi thứ hai từ một láng giềng, và nói được dấu của nó trước khi tính;
- nói được một nguyên tử hydrogen mềm đến đâu, và tìm năng lượng cùng moment lưỡng cực mà một trường mang đến cho nó;
- nói được có gì khác khi hai mức bằng nhau, và tính sự tách theo đường thẳng của mức thứ hai của hydrogen;
- quyết định được một nhiễu loạn có nhỏ hay không, và thử nó bằng một trường hợp mà bạn giải được.

## Bạn đã sẵn sàng chưa?

1. Một electron ở trạng thái thấp nhất của một cái hộp dài 1 nm. Tính trung bình thì nó ở đâu?
2. Hai mức nằm ở 2 và ở 5, và độ ghép giữa chúng là −0,85. Khi chúng trộn, bạn được hai mức nào?
3. $\sqrt{1{,}04}$ bằng bao nhiêu, không dùng máy tính?
4. Các hàm 2s và 2p của hydrogen có những năng lượng nào, tính bằng hartree?
5. Lưỡng cực cảm ứng là gì?

Đáp án như sau. Câu 1: ở chính giữa, tại 0,5 nm (Chương 3). Câu 2: khoảng 1,78 và 5,22 (Chương 7, và @eq:eig-levels). Câu 3: khoảng 1,02, vì $\sqrt{1 + x}$ gần bằng $1 + \tfrac12x$ (@sec:apx-small-table). Câu 4: cả hai đều có $-\tfrac18$ hartree (Chương 5). Câu 5: đó là một cặp đầu, một dương và một âm, mà một láng giềng hoặc một trường tạo ra trong một vật vốn không có (@sec:clouds-that-lean). Nếu câu 2 làm bạn vất vả, hãy đọc lại Mục 7.3. Cả chương này sống nhờ nó.

Một hartree là 27,2114 eV, một bohr là 52,918 pm, và ta viết $E_\mathrm{h}$ và $a_0$ cho chúng.

## Dự đoán

Một nguyên tử hydrogen đứng trong một điện trường yếu, và mức thấp nhất của nó xuống một chút. Bây giờ bạn làm cho trường mạnh gấp đôi. Độ dời của mức thay đổi thế nào?

- Nó tăng gấp đôi.
- Nó tăng gấp bốn.
- Nó giữ nguyên, vì nguyên tử không có điện tích.

Hãy viết ra lựa chọn của bạn cùng một câu nói vì sao. Rồi trả lời cũng câu hỏi ấy cho mức *thứ hai* của hydrogen. Ít người nghĩ rằng hai đáp án khác nhau.
