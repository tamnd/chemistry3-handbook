---
title: Quang phổ từ một tệp
source: content/Q2-computational-chemistry/10-spectra-from-a-file/index.md
source_hash: "a3193110"
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai mẫu đã mất nhãn. Một mẫu là ethanol, mẫu kia là dimethyl ether. Cả hai có công thức $\ce{C2H6O}$, nên cân các phân tử cũng chẳng giúp được gì. Trong phòng thì bạn nhận ra ngay, vì ethanol là chất lỏng còn dimethyl ether là chất khí. (Cả hai đều dễ bắt lửa [@pubchem2026]. Tập này làm việc trên giấy và trong máy tính. Nó không cho cách làm ra hay cách dùng một chất nào.) Nhưng giả sử thứ duy nhất bạn có là một tệp với hai đường cong hồng ngoại đo được ở @fig:irn-opening.

::: figure fig:irn-opening {fig=q2-10-opening-two-bottles width=1}
Hai đường cong hồng ngoại đo được, không có tên. Mỗi đường đến từ một màng mỏng ở gần 10 K, nơi cả hai chất đều là chất rắn. Số liệu của Cosmic Ice Laboratory thuộc NASA [@hudsongerakines2019; @hudson2020ether].
:::

Có một cuốn sách đầy đường cong quy chiếu thì @fig:irn-opening mất mười giây. Chúng tôi cấm cuốn sách ấy. Bạn chỉ được dùng một cái máy tính chưa từng thấy chất nào trong hai chất. Nó biết khối lượng của các hạt nhân, điện tích của electron, và một phương pháp từ các chương trước. Nó có gắn lại được hai cái nhãn không?

Có một cách, nhưng không phải cách mà phần lớn mọi người chờ đợi. Đường cong tính được đầu tiên mà bạn đặt lên một đường cong đo được thì không khớp. Mọi dải của nó đều đứng lệch quá xa về một phía. Nhiều sinh viên bỏ cuộc ở chỗ này và bảo phép tính sai. Thật đáng tiếc, vì độ lệch ấy có quy luật, và chỉ một con số duy nhất đã sửa được phần lớn.

Vài lần chạy của chính chúng tôi cho chương này còn chưa kết thúc, trước hết là những lần chạy cho các nguyên tử carbon. Mỗi chỗ còn đang chờ chúng đều nói rõ như vậy, và không chỗ nào có một con số thế vào.

Trước khi bắt đầu, hãy nhìn ba thứ gặp nhau trong chương này (@fig:irn-three-views).

::: figure fig:irn-three-views {fig=q2-10-three-views-acetone width=1}
Ba cách nhìn cùng một thứ. Trái: acetone, một chất lỏng trong suốt dễ bắt lửa, là hình vẽ. Giữa: chuyển động trong đó carbon và oxygen đung đưa ngược chiều nhau, là hình vẽ. Phải: một phần của đường cong đo được của một màng đông lạnh [@hudson2018acetone].
:::

Hãy tách ba phần ấy ra. Chất lỏng là thứ bạn cầm trong tay. Chuyển động là thứ máy tính tính ra, cho *một* phân tử trong khoảng không. Đường cong là thứ thiết bị vẽ, cho một số khổng lồ các phân tử chạm vào nhau. Chương này đi từ hình giữa sang hình bên phải, và đếm xem dọc đường mất đi những gì.

## Mục tiêu

Học xong chương này, bạn có thể:

- biến một danh sách các sóng và các cường độ thành một đường cong, và nói mình đã đặt vào bằng tay những gì;
- nói vì sao các sóng tính được lại quá cao, và một hệ số sửa được gì;
- tính độ chuyển dịch của một nguyên tử carbon từ một độ chắn, theo hai cách;
- kể tên những dải và những hạt nhân không có chỗ trong bất cứ phép so sánh nào;
- phân xử giữa hai cấu trúc bằng các con số, và nói mình chắc đến mức nào.

## Bạn đã sẵn sàng chưa?

1. Một chuyển động của phân tử cần gì để có một dải hồng ngoại mạnh?
2. Một chương trình biết độ cong của năng lượng ở điểm thấp nhất. Từ đó nó có được một số sóng bằng cách nào?
3. Vạch của một nguyên tử carbon dời về phía nào khi có một nguyên tử oxygen ngồi trên nó?
4. Một chất lỏng có hai hình dạng của một phân tử, theo tỉ lệ 60 và 40. Cần gì để một phổ cho thấy chỉ một vạch ở chỗ trung bình?
5. Ethanol có bao nhiêu chuyển động trong đó các nguyên tử của nó chuyển động so với nhau?

Các câu trả lời: moment lưỡng cực phải thay đổi trong lúc chuyển động (@sec:ifr-silent). Nó chia các độ cong cho các khối lượng, và căn bậc hai của kết quả cho số lần đung đưa trong một giây (@sec:ifr-spring cho hai quả cầu, @law:nmd-count cho nhiều quả). Về phía các độ chuyển dịch lớn hơn (@sec:cnm-zones). Các hình dạng phải chuyển sang nhau thật nhanh. Và $3\times9-6 = 21$.

## Dự đoán

Hãy lấy sáu chuyển động của formaldehyde, tính bằng B3LYP/6-31G*. Đặt cạnh các dải của chất khí, các sóng sẽ quá cao hay quá thấp? Và độ lệch là cùng một số cm⁻¹ cho mỗi dải, hay cùng một *phần* của mỗi dải? Hãy viết câu trả lời của bạn kèm một lí do. Bạn cần đến nó ở Mục 2.
