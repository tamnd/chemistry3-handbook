---
title: Chuẩn bị mẫu
source: content/A3-instrumental-analysis/12-sample-preparation/index.md
source_hash: 397e10bb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phòng thí nghiệm đã mua một máy đo mới. Máy cũ đúng đến một phần trăm, máy mới đúng đến nửa phần trăm. Cùng ngày hôm ấy, bản báo cáo về một bao trà được gửi đi, và nó cho biết trong lá trà có bao nhiêu caffeine. Dưới con số ghi độ không đảm bảo năm phần trăm (@fig:pre-opening). Năm ngoái, với máy cũ, cũng là năm phần trăm.

::: figure fig:pre-opening {fig=a3-12-opening-half-a-percent width=1}
Từ cái bao đến bản báo cáo qua năm mắt xích. Mắt xích cuối cùng mới tinh và sáng bóng. Các con số là một mô hình, do chúng tôi đặt ra cho chương này.
:::

*Phần còn lại từ đâu ra? Và vì sao một cái máy tốt hơn nữa cũng không tìm ra nó?* Có người trong phòng thí nghiệm nói: "Đáng lẽ ta phải mua cái đắt tiền." Đến cuối @sec:pre-squares bạn sẽ trả lời được anh ta, và trả lời bằng con số.

Máy đo trung thực theo một nghĩa hẹp. Nó cho bạn biết trong cái giọt bạn đưa cho nó có gì. Nó không thể biết rằng giọt ấy đến từ góc bao nhiều bụi. Nó không thể biết rằng một phần mười caffeine còn nằm trong đám lá ướt, hay cái nắp chai đã thêm vào một ít sắt. Mọi chuyện ấy xảy ra trước khi giọt đến nơi, và giọt thì không nhớ gì. Trong phần lớn các phép phân tích, trên đường đến máy có nhiều chuyện sai hơn là ở bên trong máy.

Bạn có thể thấy nhân vật chính của chương này trong bếp nhà mình. Đổ một cốc nước đỏ đi, rót nước sạch vào đầy cốc, và nước có màu hồng. Đổ đi rồi rót đầy lần nữa. Lần này màu nhạt hẳn. Bạn không làm gì sai, vậy mà cái cốc vẫn nhớ. *Khi nào thì một cái cốc sạch?* Có phải là khi bạn không còn thấy gì nữa?

::: figure fig:pre-three-views {fig=a3-12-three-views-extraction width=1}
Ba cách nhìn việc chuẩn bị một mẫu. Bạn thấy gì: trong bình có hai chất lỏng không trộn lẫn, với một ranh giới. Bên trong xảy ra chuyện gì: các hạt của một chất đi qua ranh giới theo cả hai chiều, và ở chất lỏng phía trên có nhiều hạt hơn. Người ta viết gì: tỉ số của hai nồng độ.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- đi theo một mẫu từ cánh đồng đến lọ nhỏ, và nói ở mỗi bước có thể xảy ra chuyện gì;
- tìm ra bước quyết định sai số của kết quả, và nói bước nào đáng bỏ tiền;
- nói vì sao bột mịn hơn thì chỉ cần lấy ít hơn, và lấy một lượng tí xíu thì phải trả giá gì;
- tính xem nhiều phần nhỏ làm tốt hơn một phần lớn bao nhiêu, và lợi thế ấy dừng ở đâu;
- tính xem sau một chuỗi bước còn lại bao nhiêu chất, và dung dịch đã đặc lên bao nhiêu lần;
- tìm ra nguồn gốc của mẫu trắng.

## Bạn đã sẵn sàng chưa?

1. Một mẫu có độ phân tán 3 phần trăm từ một nguồn và 4 phần trăm từ một nguồn khác. Độ phân tán do cả hai là bao nhiêu?
2. Trong một cái túi có hạt to và hạt nhỏ, và có người xách nó xuống cầu thang. Hạt nhỏ nằm ở đâu?
3. Người ta thêm vào 5,0 mg, và phương pháp tìm thấy 4,5 mg. Độ thu hồi của phương pháp là bao nhiêu?
4. Trong một cái bình có hai chất lỏng không trộn lẫn. Một chất có $K = 3$ giữa hai chất lỏng ấy, điều đó có nghĩa là gì?
5. Trong mẫu trắng có gì?

Câu 1: 5 phần trăm, vì cái cộng lại là các bình phương (@eq:sca-squares-add): $\sqrt{9 + 16} = 5$. Câu 2: ở dưới đáy (@sec:qst-divide). Câu 3: 90 phần trăm (@def:sep-recovery). Câu 4: trong một chất lỏng, chất ấy đặc gấp ba lần trong chất lỏng kia (@sec:dis-two-places). Câu 5: mọi thứ mà mẫu nhận thêm trên đường đi, nhưng không có mẫu (@def:tru-blank). Nếu câu 1 khó, hãy đọc lại về các bình phương trước khi đi tiếp. Cả @sec:pre-squares dựa vào chúng.

## Dự đoán

Bạn có 30 mL nước sạch để tráng một cái cốc. Mỗi lần bạn đổ cốc đi, 2 mL ở lại trong cốc. Bạn có thể tráng một lần với 30 mL, hoặc ba lần, mỗi lần 10 mL. Làm theo cách thứ hai thì cốc sạch hơn bao nhiêu? Gấp 1,5 lần, gấp 3 lần, hay hơn 10 lần? Hãy viết dự đoán của bạn ra. Câu trả lời nằm ở @sec:pre-rinse, và trong bài thực hành của chương này bạn có thể thử bằng chính tay mình.
