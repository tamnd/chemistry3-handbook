---
title: Hiểu sai về phổ tính được
source: content/Q2-computational-chemistry/10-spectra-from-a-file/09-wrong-about-computed-spectra.md
source_hash: "3b9736f1"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba câu nghe có vẻ đúng. Hãy trả lời từng câu hỏi trước khi đọc tiếp.

::: misconception mis:irn-must-lie-on (Các vạch tính được phải nằm trên các dải)
Bạn đặt các vạch tính được lên đường cong đo được, và tất cả đều đứng lệch sang trái. Vậy phép tính có cấu trúc sai, hoặc chương trình bị hỏng. Có phải không?

Trước hết hãy nhìn xem chúng lệch *thế nào*. Nếu mọi vạch đều quá cao gần như cùng một phần, thì bạn đang thấy phương pháp và hình dạng của thung lũng (@sec:irn-two-gaps). Một hệ số kéo chúng xuống. Nếu một vạch lệch hơn hẳn các vạch khác thì bạn có điều để suy nghĩ: một liên kết hydrogen, một cặp Fermi, hoặc một cấu trúc sai. Ngay cả một kết quả điều hoà hoàn hảo cũng sẽ quá cao từ 2 đến 4 %. Chúng tôi không tìm thấy nghiên cứu nào về ý nghĩ này ở người học.
:::

::: misconception mis:irn-factor-is-a-trick (Hệ số che giấu các sai số)
"Anh cứ nhân với 0,96 cho đến khi khớp. Có mẹo như thế thì cái gì tôi cũng khớp được." Bạn làm được không?

Hãy thử xem. Một con số không thể dời một vạch lên và một vạch khác xuống. Nó không đổi được thứ tự của các vạch hay cường độ của chúng, và không tạo ra được một dải ở chỗ không có dải nào. Với formaldehyde, một con số đưa sáu dải từ độ lệch lớn nhất 135 cm⁻¹ xuống còn 26, nên năm dải trong số đó là một phép thử. Còn với phân tử của chính bạn thì bạn thậm chí không chọn con số ấy: nó đã được khớp với những phân tử khác (@sec:irn-whose-factor). Mẹo thật sự sẽ là một hệ số *cho từng dải*. Khi ấy người phê bình nói đúng. Chúng tôi không tìm thấy nghiên cứu nào về ý nghĩ này.
:::

::: misconception mis:irn-large-sigma (Độ chắn lớn là độ chuyển dịch lớn)
Trong tệp, một nguyên tử carbon có 190 ppm và một nguyên tử khác có 130. Vậy vạch của nguyên tử thứ nhất ở xa hơn về bên trái, tại độ chuyển dịch lớn hơn. Có đúng không?

Ngược lại mới đúng. Độ chắn là phần mà các electron *giữ lại*, không cho đến hạt nhân. Độ chuyển dịch cho biết từ trường lọt qua nhiều hơn bao nhiêu so với trong tetramethylsilane. Ở đâu $\sigma$ lớn thì $\delta$ nhỏ (@sec:irn-reference). Hãy kiểm tra bằng một nguyên tử carbon mà bạn biết: C=O có độ chuyển dịch lớn nhất trong tất cả và con số nhỏ nhất trong tệp. Về ý nghĩ này chúng tôi cũng không tìm thấy nghiên cứu nào.
:::

Ý nghĩ tiếp theo là về một dải *không* có mặt. Một đường cong đo được có một dải, mà hàng tính được không có vạch nào ở chỗ ấy. Một đồng nghiệp bảo: thế thì mẫu hẳn là bẩn. @fig:irn-missing có một trường hợp như vậy.

::: figure fig:irn-missing {fig=q2-10-error-missing-band width=1}
Một phần đường cong đo được của acetone đông lạnh, phóng to 40 lần [@hudson2018acetone], và các vạch tính được của acetone trong cùng phần ấy. Các vạch là từ B3LYP/6-31G* với hệ số 0,960, do người khác tính [@cccbdbwaves2022].
:::

Dải gần 3400 cm⁻¹ đứng ở khoảng gấp đôi 1712. Nó là của chính acetone, và cái bát trong chương trình không có dải hoạ âm (@law:irn-no-band). Một mẫu có thể bẩn, nhưng một vạch vắng mặt không chứng tỏ điều đó. Trước hết hãy đi qua danh sách những dải mà không tệp nào thuộc loại này có.
