---
title: Điều mà ngẫu nhiên không làm
source: content/F1-mathematics-for-chemists/11-counting-and-chance/07-what-chance-does-not-do.md
source_hash: ba55c558
translator: agent:vi-2026-12
reviewed_by: ""
---

Khó mà cảm được ngẫu nhiên. Đầu óc ta đi tìm nguyên nhân, và đằng sau mỗi chỗ gồ lên trong một dãy số nó đều tìm ra một nguyên nhân. Năm ý dưới đây rất dễ tin, cả với những người mặc áo choàng phòng thí nghiệm. Sau mỗi câu hỏi, hãy dừng lại và tự trả lời trước.

::: misconception mis:cha-small-sample (Một mẫu nhỏ không nhất thiết giống cái toàn thể)
Mười nhóm, mỗi nhóm tung 10 đồng xu. Phần lớn dự tính được 5 mặt ngửa, hoặc 4 hay 6. Bao nhiêu nhóm được 3 hay ít hơn, hoặc 7 hay nhiều hơn?

Khoảng một phần ba: xác suất của chuyện ấy là 34 phần trăm. Ở @fig:cha-small-samples, nó xảy ra với năm trong mười nhóm. Đồng xu của các nhóm ấy có hỏng không? Không, họ chỉ có *ít* đồng xu. Với 100 đồng xu, độ phân tán chỉ là 5 trên 100, và các nhóm trông gần giống nhau (@sec:cha-hundred-coins). Một nhóm trong đó chỉ có 37 mặt ngửa, và đó cũng là ngẫu nhiên: cứ chín lần lấy mười nhóm thì khoảng một lần có một nhóm lệch như thế. Năm 1971, Amos Tversky và Daniel Kahneman đặt tên cho nhầm lẫn này trong nhan đề một bài báo, "Belief in the law of small numbers", nghĩa là "Tin vào định luật các số nhỏ" [@tversky1971]. (Chúng tôi chỉ xem nhan đề.) Trong phòng thí nghiệm nó trông như thế này: hai lần đọc khớp nhau, và ai đó viết rằng phương pháp có độ chụm cao.
:::

::: figure fig:cha-small-samples {fig=f1-11-small-samples width=1}
Tỉ lệ mặt ngửa của mười nhóm có 10 đồng xu và của mười nhóm có 100 đồng xu, mô phỏng với số khởi đầu 1. Dải tô màu đi ra mỗi bên của một nửa một $\sigma$.
:::

::: misconception mis:cha-most-likely (Kết quả có xác suất lớn nhất không phải là kết quả hay gặp)
Bạn tung một triệu đồng xu. Số mặt ngửa nào có xác suất lớn nhất, và xác suất ấy là bao nhiêu?

Đó là 500 000, và nó đến khoảng một lần trong 1250 lần thử. Với 100 đồng xu, con số tốt nhất còn có 8 phần trăm. Bạn lấy càng nhiều đồng xu thì *từng con số một* càng có xác suất nhỏ, kể cả con số tốt nhất, vì bên cạnh nó có nhiều con số hơn. Vậy một lí thuyết không bị bác bỏ khi giá trị có xác suất lớn nhất không đến. Hãy hỏi xác suất của một *khoảng*, chẳng hạn hai $\sigma$ về mỗi bên (@sec:cha-hundred-coins).
:::

::: misconception mis:cha-same-energy (Một nhiệt độ không phải là một năng lượng)
Mọi phân tử trong một cốc nước có cùng nhiệt độ. Chúng có cùng năng lượng không?

Chúng thậm chí không *có* nhiệt độ. Nhiệt độ thuộc về đám đông, và nó cho biết các xác suất giảm dốc đến đâu từ năng lượng này sang năng lượng kế tiếp (@sec:cha-exponential). Trong các liên kết của iodine ở 25 °C, 64 phần trăm không có gói nào và 1 phần trăm có bốn gói. Tốc độ của các phân tử khí cũng trải ra (@sec:slow-ones-and-fast-ones). Cho mọi phân tử cùng một năng lượng, thì sau đủ nhiều va chạm, sự phân tán lại có mặt, như ở @fig:cha-quanta-shuffle. Sự phân tán này không phải là chuyện nhỏ. Phản ứng xảy ra được là nhờ số ít phân tử có nhiều năng lượng.
:::

::: misconception mis:cha-crowded (Chúng không đi về nơi còn chỗ)
Trong một cái hộp có 100 phân tử ở bên trái và 40 ở bên phải. Một lúc sau, mỗi bên có 70. Cái gì đã đẩy các phân tử về bên vắng hơn?

Không có gì cả. Không phân tử nào biết nửa kia đông đến đâu (@sec:cha-walk). Cứ để mỗi phân tử bước ngẫu nhiên, thì sau một lúc một nửa của mỗi đám đông đã qua giữa. Đó là 50 sang phải và 20 sang trái, như @fig:cha-crowded cho thấy. Vậy số sang phải nhiều hơn số sang trái 30, chỉ vì bên trái có nhiều phân tử hơn để đi. 20 phân tử kia đã đi *vào* đám đông, và không có gì giữ chúng lại. Khi hai bên bằng nhau, việc qua lại vẫn tiếp diễn, chiều này nhiều bằng chiều kia.
:::

::: figure fig:cha-crowded {fig=f1-11-crowded width=1}
Có dòng đi về một phía mà không có gì đẩy. Ở mỗi bên, một nửa số phân tử đi qua giữa. Các phân tử tô màu là những phân tử đi qua.
:::

::: misconception mis:cha-every-heap (Không phải đống nào cũng có hình chuông)
Có người đo 200 lần xem phải đợi bao lâu mới đến chớp sáng kế tiếp của một nguồn yếu. Người ấy ghi trung bình và độ lệch chuẩn, rồi vẽ một hình chuông bằng hai số đó. Sai ở đâu?

Hình chuông ấy kéo dài xuống dưới số không rất xa, mà không lần đợi nào ngắn hơn không. Các lần đợi dồn lại ở phía ngắn và có một cái đuôi dài, như các năng lượng của một đám đông. Đống số nào cũng có trung bình và độ lệch chuẩn, nhưng chỉ với hình chuông thì chúng mới kể hết câu chuyện. Hình chuông cần một *tổng* của nhiều bước nhỏ và độc lập (@sec:cha-bell-ends). Vậy hãy vẽ đống số trước khi tính bất cứ gì. F3 cũng đòi hỏi như thế với các lần đọc của bạn (@sec:sca-more-causes).
:::

Một thói quen giúp được với cả năm ý. Trước khi giải thích một con số, hãy hỏi nó sẽ lệch bao xa nếu chẳng có chuyện gì xảy ra. Với một số đếm, bạn trả lời được bằng tính nhẩm: căn của nó. Chỉ những gì nằm hẳn ra ngoài mới cần một câu chuyện.
