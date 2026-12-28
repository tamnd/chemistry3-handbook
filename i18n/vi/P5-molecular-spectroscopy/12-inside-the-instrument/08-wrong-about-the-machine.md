---
title: Nghĩ sai về cái máy
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/08-wrong-about-the-machine.md
source_hash: aad65bfb
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ba câu cần cẩn thận {#sec:ftr-misconceptions}

::: misconception mis:ftr-one-after-another (Máy nhìn lần lượt từng màu)
Cái phổ làm xong được vẽ từ trái sang phải, thường là trên màn hình ngay trước mắt bạn. Vì vậy trông như thể cái máy đi dọc theo thang đo, và tấm gương di chuyển chỉ vào từng màu một. Các máy dùng khe ngày trước đúng là hoạt động như thế. Chúng tôi không tìm thấy nghiên cứu nào hỏi người học về hình dung này. Một nghiên cứu năm 2004 xem sinh viên của một môn học đầu tiên hiểu bốn cái máy ra sao, và một trong bốn cái dùng ánh sáng hồng ngoại [@miller2004]. Chúng tôi chỉ đọc phần tóm tắt của nó.

Trong một cái máy có gương, không có khoảnh khắc nào thuộc về một màu. Mọi màu ở trên đầu dò suốt thời gian. Nếu bạn cho gương dừng ở nửa đường, bạn không có một nửa phổ. Bạn có *cả* phổ, chỉ là kém sắc hơn (@fig:ftr-wrong-raw).

*Một câu tốt hơn:* mỗi số đo biết một chút về mọi màu, và phổ hiện ra từ phép cộng (@sec:ftr-spike, @sec:ftr-ask-one).
:::

::: figure fig:ftr-wrong-raw {fig=p5-12-wrong-raw-is-a-spectrum width=1}
Bên trái là hình dung sai: người ta tưởng tín hiệu thô là một phổ, và mỗi đoạn của quãng đường là một đoạn của thang số sóng. Bên phải là hình dung đúng: một đoạn của quãng đường chứa mọi màu.
:::

::: misconception mis:ftr-more-points (Nhiều điểm hơn thì phổ mịn hơn)
Một bức ảnh có nhiều điểm ảnh hơn thì cho thấy nhiều hơn. Sao phổ lại khác? Chúng tôi đã tìm một nghiên cứu về câu này và không thấy.

Một tệp có thể có một điểm cho mỗi phần trăm của một số sóng mà vẫn đến từ một tấm gương chỉ đi một milimét. Khi ấy các điểm nằm sát nhau trên một ngọn đồi trơn. Ngọn đồi không vì thế mà thon lại. Cái tách được hai vạch là quãng đường của gương, không gì khác (@rem:ftr-zeros).

*Một câu tốt hơn:* quãng đường làm phổ mịn hơn, còn thêm điểm chỉ làm đường cong tròn trịa hơn (@sec:ftr-out-of-step).
:::

::: misconception mis:ftr-more-scans (Nhiều lượt quét hơn thì vạch hẹp hơn)
Nhiều lượt quét hơn làm phổ "tốt hơn", và một vạch hẹp cũng là "tốt hơn". Thế là hai điều bị lẫn vào nhau. Với câu này, chúng tôi cũng không tìm thấy nghiên cứu nào.

Hãy nhìn @fig:ftr-noise. Từ đường cong đầu tiên đến đường cuối cùng, nhiễu co lại còn một phần tư, và bề rộng của các vạch giữ nguyên. Một trăm lượt quét ngắn là một phổ yên tĩnh nhưng cùn.

*Một câu tốt hơn:* lượt quét mua sự yên tĩnh, còn quãng đường mua độ sắc (@sec:ftr-again).
:::

## Một chú thích trung thực nói gì {#sec:ftr-caption}

Bây giờ bạn biết người ta đã chọn những gì trước khi một phổ nằm trước mặt bạn. Một chú thích tốt cho bạn biết điều đó, và nó chỉ cần một hai dòng (@fig:ftr-settings).

::: figure fig:ftr-settings {fig=p5-12-settings-under-a-spectrum width=1}
Dưới một phổ nên ghi những gì, và bạn kết luận được gì từ đó. Ví dụ này do chúng tôi tự nghĩ ra.
:::

Nếu một phổ không có dòng nào như thế, bạn vẫn tìm ra được nhiều điều. Một vạch của chất khí ở áp suất thường rộng khoảng 0,1 đến 0,2 cm⁻¹. Nếu nó được vẽ rộng 2 cm⁻¹, đó là do cái máy. Nhiễu lộ ra ở một đoạn không có dải nào. Nước lộ ra ở gần 1600 và gần 3700 cm⁻¹. Và nếu mặt đất xuống dưới 0 ở bên cạnh một vạch mạnh, tín hiệu đã bị cắt cụt.
