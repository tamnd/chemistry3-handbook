---
title: Phương trình tốc độ và những giai đoạn ẩn
source: content/O3-physical-organic-chemistry/05-rate-laws-and-hidden-steps/index.md
source_hash: a816963b
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:hid-opening-ticket-window {fig=o3-05-opening-ticket-window width=1}
Một ô bán vé và một người bán vé, vẽ hai lần. Bên trái, người bán vé chờ khách. Bên phải, khách chờ người bán vé.
:::

Một nhà ga có đúng một ô bán vé. Khi ít khách đến, càng đông khách thì càng bán được nhiều vé. Khách đông gấp đôi thì người bán vé bán được gấp đôi. Rồi đến đợt nghỉ lễ, và có điều gì đó thay đổi. Mỗi tấm vé làm mất mười giây. Vậy là sáu vé mỗi phút, dù có tám người hay tám mươi người đứng đó (@fig:hid-opening-ticket-window).

Bây giờ hãy che ô cửa và người bán vé lại. Bạn chỉ thấy có bao nhiêu người đến và bán được bao nhiêu vé. Bạn vẽ con số này theo con số kia. Đầu tiên là một đường thẳng, rồi một chỗ cong, rồi một đoạn nằm ngang. Chỉ nhìn đồ thị ấy, bạn có nói được là có một người bán vé không? Bạn có nói được cả chuyện người ấy cần bao lâu cho một tấm vé không?

Một cái bình phản ứng chính là một ô cửa bị che như thế. Bạn thấy cái gì đi vào, cái gì đi ra, và nhanh chậm thế nào. Có khi tốc độ tăng theo một chất tham gia, rồi cong đi và thôi không tăng nữa. Có khi tốc độ giảm dần trong lúc phản ứng làm ra chính sản phẩm của nó. Cả hai đều là lời nhắn của một chất mà chưa ai đựng được vào chai. Trong chương này bạn học đọc những lời nhắn ấy, và học cả cách nghi ngờ chúng.

::: figure fig:hid-three-views-hidden-step {fig=o3-05-three-views-hidden-step width=1}
Một phản ứng đi qua một chất trung gian ẩn, nhìn theo ba cách: điều bạn thấy, điều các hạt làm, và điều các kí hiệu nói. Các con số là của một mô hình.
:::

@fig:hid-three-views-hidden-step gom cả chương vào một dải. Cái bình trông thật tẻ nhạt. Ở giữa, một cặp được tạo thành, và phần lớn các cặp lại rời nhau ra. Bên phải là một phương trình tốc độ có một phân số. Phân số ấy là dấu vết của cái cặp.

## Mục tiêu

Học xong chương này, bạn có thể:

- lên kế hoạch cho một lần chạy trong đó chỉ một chất tham gia còn ảnh hưởng đến tốc độ, và nói tung độ gốc có nghĩa gì;
- chứng minh và vẽ một phương trình tốc độ có chỗ cong, rồi đọc ra hai hằng số từ đó;
- phân biệt một cặp nằm trên đường với một cặp nằm trong ngõ cụt, và nêu tên thí nghiệm nhìn ra chỗ khác nhau;
- tính xem cần bao nhiêu ion chung để hãm phản ứng còn một nửa tốc độ;
- nói điều gì đang xảy ra khi ion chung *không* hãm;
- xếp thứ tự bốn loại bằng chứng cho một chất ẩn, và nói mỗi loại không cho thấy được điều gì.

## Bạn đã sẵn sàng chưa?

1. Một hằng số tốc độ bậc một bằng $\qty{0.0139}{s^{-1}}$. Chu kì bán huỷ dài bao nhiêu?
2. Một chất ẩn B được tạo ra với tốc độ $k_1[\ce{A}]$ và ra đi theo hai đường, $k_{-1}[\ce{B}]$ và $k_2[\ce{B}]$. Nếu $[\ce{B}]$ hầu như không đổi thì nó bằng bao nhiêu?
3. Trong một phản ứng SN1, chất tham gia nào vắng mặt trong phương trình tốc độ, và vì sao?

Đáp án là thế này. Câu 1 là $0{,}693/0{,}0139 = 50$ giây. Câu 2: phần tạo ra bằng phần ra đi, vậy $[\ce{B}] = k_1[\ce{A}]/(k_{-1} + k_2)$. Câu 3 là tác nhân nucleophile. Nó đến sau giai đoạn nắm gần hết quyền quyết định (@sec:sub-two-steps). Nếu bạn đúng hai trong ba câu, hãy đi tiếp. Nếu không, hãy đọc hai khung dưới đây trước.

> **Trạng thái dừng.** Một chất ẩn vừa được tạo ra vừa bị dùng hết. Sau một lúc đầu ngắn ngủi, hai dòng gần bằng nhau, và lượng nhỏ xíu của chất ấy hầu như không đổi nữa. Vậy bạn được phép viết *tạo ra = dùng hết* rồi giải ra lượng ấy (@def:nev-steady-state). Kết quả là tốt khi chất ấy ra đi nhanh hơn nhiều so với khi được tạo ra. Tập P4 chứng minh điều này cùng mọi giới hạn của nó. Ở đây ta chỉ dùng.

> **Cân bằng nhanh đứng trước giai đoạn sau.** Khi đường về nhanh hơn đường đi tiếp rất nhiều, giai đoạn đầu ở gần cân bằng, và hằng số cân bằng cho biết lượng của chất ẩn (@def:nev-pre-equilibrium). Trạng thái dừng chứa sẵn trường hợp này. Bạn gặp nó khi $k_2$ nhỏ so với $k_{-1}$.

Thêm một lời trước khi bắt đầu. Người ta hay nói "giai đoạn chậm" như thể phản ứng nào cũng có một giai đoạn như vậy. Trong tập này, ta chỉ dùng chữ ấy khi có một giai đoạn nắm gần hết quyền quyết định tốc độ (@def:nev-rate-control). Ở chỗ cong sắp tới, vẫn một giai đoạn ấy giữ quyền quyết định ở mọi nồng độ. Cái dời đi là chỗ các phân tử đứng chờ (@sec:hid-valley).

## Dự đoán

Một phản ứng SN1 trong nước pha ethanol làm thoát ra chloride. Bạn chạy phản ứng này hai lần. Ở lần thứ hai, trong bình có sẵn muối ăn ngay từ đầu. Phản ứng nhanh hơn, chậm hơn hay vẫn như cũ? Hãy viết câu trả lời cùng một lí do. Rồi viết xem bạn phải thấy điều gì thì mới chịu bỏ câu trả lời ấy. @sec:hid-the-brake có nửa đầu của lời giải, còn @sec:hid-no-brake có nửa sau.
