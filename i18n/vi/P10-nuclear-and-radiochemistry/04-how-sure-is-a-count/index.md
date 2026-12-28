---
title: Một số đếm chắc đến đâu?
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/index.md
source_hash: 10151440
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:sur-opening-twelve-and-seven {fig=p10-04-opening-twelve-and-seven width=1}
Một hòn đá, một máy đếm, mỗi lần một phút. Giữa hai bức hình không có gì bị xê dịch.
:::

Một máy đếm đứng cạnh một mẩu đá. Trong một phút, mỗi lần có một tia trúng nó thì nó kêu lách tách một tiếng. Rồi màn hình hiện số 12. Bạn cho máy chạy lại. Sau phút thứ hai, màn hình hiện số 7.

Không ai chạm vào hòn đá. Không ai chạm vào máy đếm. *Số nào trong hai số ấy đúng?*

Bạn có thể đi tìm nguyên nhân. Có lẽ ai đó vừa đi ngang, hay pin đang yếu. Bạn cũng có thể đếm lần thứ ba rồi lấy số nào ra hai lần. Trong phần lớn hoá học, cả hai ý đều hay. Ở đây chúng chẳng dẫn đến đâu, vì trong phút thứ hai hòn đá vẫn phóng xạ y như trong phút thứ nhất. Cái thay đổi là sự may rủi. Mỗi nguyên tử phân rã lúc nào nó phân rã (@sec:dec-no-age), và không phút nào phải giống phút trước.

Vậy một số đếm không bao giờ là lời cuối cùng. Nó là lời mách về một điều đều đặn nấp đằng sau. Lời mách ấy tốt đến đâu? Điều bất ngờ của chương này là bạn đọc được câu trả lời từ chính số đếm, chỉ với một phím của máy tính bỏ túi. *Nhờ vậy mà một tuổi, một liều hay một lượng vết trở nên đáng tin, trong tập này và trong mọi bản báo cáo mà bạn sẽ đọc.*

::: figure fig:sur-three-views {fig=p10-04-three-views-counting width=1}
Ba cách nhìn một số đếm. Bạn thấy một con số. Đằng sau nó, các nguyên tử phân rã ngẫu nhiên, và phần lớn các tia đi trượt máy đếm. Các kí hiệu nói điều gì hiện ra khi bạn lặp lại phút ấy nhiều lần.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một số đếm kèm độ không chắc của nó, và nói phải đếm bao lâu để đạt một phần trăm;
- tính xác suất để không thấy gì cả;
- trừ số đếm nền, và mang theo cả hai độ không chắc;
- nói bằng con số "không phát hiện" nghĩa là gì;
- đi từ tiếng lách tách đến số phân rã, và nhận ra khi nào một máy đếm quá chậm;
- gọi tên một nuclit từ các vạch trong một phổ gamma.

## Bạn đã sẵn sàng chưa?

1. Một chiếc cân cho $\qty{3.00}{g}$ với độ không đảm bảo đo chuẩn $\qty{0.04}{g}$, một chiếc khác cho $\qty{2.00}{g}$ với $\qty{0.03}{g}$. Hai khối lượng chênh nhau bao nhiêu, và hiệu ấy chắc đến đâu?
2. Bạn tung một đồng xu một trăm lần. Thường thì bạn sẽ lệch khỏi 50 lần ngửa khoảng bao nhiêu?
3. Một mẫu trắng cũng cho một tín hiệu nhỏ. Vì sao người làm hoá học vẫn đo nó?
4. Một nguyên tử caesium-137 (xesi) đã đợi một trăm năm mà chưa phân rã. Bây giờ đã đến lượt nó chưa?

Hãy so lại. Ở câu 1, hiệu là $\qty{1.00}{g}$, và các độ không chắc cộng với nhau dưới dạng bình phương: $\sqrt{0.04^2 + 0.03^2} = \qty{0.05}{g}$ (@eq:sca-squares-add). Ở câu 2 là khoảng 5, bằng nửa căn bậc hai của số lần tung (@eq:cha-root). Ở câu 3, mẫu trắng cho biết phương pháp hiện ra gì khi không có gì để tìm (@sec:cal-two-errors). Ở câu 4, chưa đến lượt nó. Trong năm tới nó có cùng xác suất phân rã như một nguyên tử vừa được tạo ra sáng nay. Hãy đọc các ô dưới đây nếu có câu nào bạn chưa trả lời được dễ dàng.

> **Độ không đảm bảo đo chuẩn.** Số $u(x)$ đi sau một kết quả $x$ nói giá trị thật có thể nằm cách nó bao xa (F3, Mục 1.3). Khi bạn viết $52 \pm 3$ thì số 3 chính là số ấy. Khoảng hai lần trong ba lần, giá trị thật nằm trong một khoảng như thế, và khoảng 19 lần trong 20 lần, nó nằm trong một khoảng rộng gấp đôi. Điều này đúng khi các sai số theo một đường cong hình chuông.

> **Becquerel.** Một becquerel, 1 Bq, là một phân rã trong một giây. Nó thuộc về *mẫu*. Một tốc độ đếm, tính bằng số tiếng lách tách mỗi phút, thuộc về *máy đếm*. Hai thứ ấy không bao giờ là một, và Mục 4.5 bắc cây cầu giữa chúng.

> **Trung bình và độ phân tán.** Trung bình của nhiều số đọc là tổng của chúng chia cho số lượng của chúng. Độ phân tán nói một số đọc đơn lẻ thường nằm cách trung bình bao xa. Bạn tính nó bằng cách bình phương từng khoảng cách đến trung bình, lấy trung bình của các bình phương, rồi khai căn.

## Chương này đứng ở đâu

Chương 3 hỏi các nguyên tử phân rã *khi nào*. Chương này hỏi người đếm chúng có thể biết được gì. Sai số nói chung thuộc về Tập F3, còn giới hạn phát hiện của một phương pháp hoá học thuộc về @sec:cal-two-errors. Ở đây là một trường hợp của cả hai, và là trường hợp dễ chịu nhất: độ lớn của độ không chắc được cho không. Chương 7 mang độ không chắc này vào tuổi của một mẩu xương, và Chương 12 cần nó khi người ta biết một nguyên tố chỉ nhờ tám nguyên tử.

Mọi số đếm trong chương này đều nằm trên giấy. Không ai phải mua một máy đếm hay đi tìm một thứ phóng xạ, và một máy đếm bán với giá rẻ không cho biết liều nào cả. Liều là gì thì Chương 6 sẽ nói.

## Dự đoán

Bạn đếm một phút và được 100. Phải đếm bao lâu để chắc hơn mười lần?

- 10 phút
- 100 phút
- một ngày

Hãy viết ra lựa chọn của bạn và một lí do. Câu trả lời nằm ở Mục 4.1.
