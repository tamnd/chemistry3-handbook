---
title: Sáu ý sai về các trạng thái
source: content/Q1-quantum-chemistry/03-states-and-operators/09-wrong-about-states.md
source_hash: 1d841445
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương này đầy những từ nhỏ mà ở nhà có nghĩa khác: trung bình, kì vọng, bất định, dừng. Từ nào cũng giăng một cái bẫy. Ở mỗi khung, hãy dừng lại sau câu hỏi và trả lời, rồi mới đọc tiếp.

::: misconception mis:ope-average-is-a-value (Trung bình không phải là điều bạn sẽ gặp)
Một trạng thái là tổng của hai mức 0,38 và 1,50 eV với phần bằng nhau. Bạn đo năng lượng của một electron. Dụng cụ sẽ chỉ số nào?

Nó chỉ 0,38 hoặc 1,50 eV. Trung bình 0,94 eV chỉ hiện ra khi bạn cộng nhiều kết quả rồi chia (@fig:ope-error-average-as-value). Zhu và Singh đã hỏi hơn 200 sinh viên rằng có thể viết năng lượng trung bình của một tổng hai mức theo những cách nào. Với 18 % sinh viên, chỉ có diện tích với toán tử là đúng. Họ không thấy rằng trung bình của nhiều phép đo cũng là con số ấy [@zhu2012]. Trước hết hãy hỏi: một electron, hay nhiều (@sec:ope-one-energy)?
:::

::: figure fig:ope-error-average-as-value {fig=q1-03-error-average-as-value width=0.95}
Hình sai, bị gạch chéo: electron nào cũng mang năng lượng trung bình. Hình đúng: mỗi electron cho một mức, và trung bình nằm giữa hai mức.
:::

::: misconception mis:ope-every-state-moves (Trạng thái có năng lượng xác định thì không chuyển động)
Một electron ở mức 2 của một cái hộp. Nó có năng lượng chuyển động 1,5 eV. Đám mây của nó có chạy qua chạy lại không?

Đám mây đứng yên, bây giờ và cả năm sau. Theo thời gian, chỉ có cái kim chung là thay đổi, và không phép đo nào thấy được nó (@sec:ope-stands-still). Đám mây chuyển động khi trong trạng thái có ít nhất hai năng lượng khác nhau (@fig:ope-error-state-moves-because-it-must). Trong cùng cuộc khảo sát ấy, lỗi hay gặp nhất về một trạng thái như thế là cho rằng vị trí trung bình và động lượng trung bình của nó thay đổi theo thời gian [@zhu2012]. Mấy chữ "năng lượng chuyển động" dễ gây hiểu lầm. Chúng nghĩa là trong trạng thái có những động lượng mang cả hai dấu, không phải là có cái gì đang đi.
:::

::: figure fig:ope-error-state-moves-because-it-must {fig=q1-03-error-state-moves-because-it-must width=0.95}
Hình sai, bị gạch chéo: một quả bóng chạy trong mức 2. Hình đúng: đám mây của mức 2 vào ba thời điểm, lúc nào cũng thế. Ở dưới là một tổng của hai mức, và đám mây của nó thì chuyển động thật.
:::

::: misconception mis:ope-uncertainty-is-dirt (Độ bất định không phải là sai số của phép đo)
Một dụng cụ mới đo vị trí tốt gấp trăm lần dụng cụ cũ. Nó có giúp được gì để thắng hệ thức bất định không?

Không. Hệ thức nói về độ trải của các *kết quả* trên nhiều cái hộp như nhau, và một dụng cụ hoàn hảo cũng tìm ra độ trải ấy (@fig:ope-error-uncertainty-is-dirt). Zhu và Singh cho biết sinh viên thường không tách riêng hai thứ này, độ bất định của trạng thái và sai số của một thí nghiệm [@zhu2012]. Trong chứng minh ở @sec:ope-product không có dụng cụ nào.
:::

::: figure fig:ope-error-uncertainty-is-dirt {fig=q1-03-error-uncertainty-is-dirt width=0.95}
Hình sai, bị gạch chéo: một bàn tay vụng về va vào electron. Hình đúng: nhiều cái hộp như nhau, mỗi hộp nhìn một lần, và các chấm nằm xa nhau.
:::

::: misconception mis:ope-hidden-knowledge (Tổng không phải là hỗn hợp của hai loại)
Một trăm cái hộp, hộp nào cũng ở trong tổng của mức 1 và mức 2. Một người bạn nói: "Vậy thì năm mươi hộp ở mức 1 và năm mươi hộp ở mức 2. Chỉ là ta không biết hộp nào." Làm sao thử điều này?

Hãy nhìn vị trí, lúc bắt đầu đung đưa. Nếu năm mươi hộp ở mức 1 và năm mươi hộp ở mức 2, bạn sẽ gặp một nửa số electron ở nửa trái, vì cả hai mức nhìn từ trái hay từ phải đều như nhau. Nhưng với cái tổng, bạn gặp ở đó 92 trong 100 (@sec:ope-two-hands). Số hạng có mặt cả hai mức làm nên chỗ khác, và một hỗn hợp thì không có nó.
:::

::: misconception mis:ope-hamiltonian-is-energy (Toán tử không phải là con số)
$\hat H\psi = E\psi$ có đúng với mọi trạng thái không?

Chỉ đúng với các trạng thái dừng. Với một tổng của hai mức, $\hat H\Psi$ có hình dạng khác $\Psi$ (@sec:ope-four-functions). Định luật cho mọi trạng thái là định luật có thời gian, @eq:ope-time. Và cho một toán tử tác dụng thì không phải là đo. Đó là một phép tính trên giấy. Phép đo cho một giá trị riêng, và không toán tử nào nói trước đó là giá trị nào.
:::

::: misconception mis:ope-complex-is-unreal (Có chữ i không có nghĩa là không có thật)
Sóng có $\mathrm{i}$ ở trong là sóng "ảo". Vậy electron có ít thật hơn quả bóng không?

Từ ấy là một chuyện ngẫu nhiên của lịch sử. Một số phức là hai số thường, và một cái kim trên mặt đồng hồ cho thấy cả hai (@sec:ope-clock-hands). Ta cần hai số, vì sóng phải nói bao nhiêu *và* hướng nào. Mọi thứ bạn đo đều đến từ $\psi^*\psi$ và từ các trung bình, và chúng là những số thực.
:::

Với ba ý cuối, chúng tôi không tra nghiên cứu nào. Đó là những chỗ nhầm mà lời lẽ của chương này dễ gây ra.
