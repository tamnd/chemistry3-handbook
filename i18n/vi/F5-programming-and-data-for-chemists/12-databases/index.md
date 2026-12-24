---
title: Cơ sở dữ liệu
source: content/F5-programming-and-data-for-chemists/12-databases/index.md
source_hash: 031763b1
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:dbs-opening {fig=f5-12-opening-two-numbers width=1}
Hai con số cho một lọ nước, và mặt sau của một phong bì. Tổng của con số bên trên là 105. Chữ số nào phải đứng ở cuối nó?
:::

Một đồng nghiệp gửi cho bạn một danh sách các chất. Ở dòng của nước có con số 7732-81-5. Trông nó như mọi số CAS khác: vài chữ số, một dấu nối, hai chữ số, một dấu nối, một chữ số. Bạn không có máy tính bên mình, không sách, không điện thoại. Bạn có một phong bì và một cây bút chì. Sau nửa phút, bạn biết rằng không chất nào trên đời mang số này.

Làm sao bạn biết được? Chẳng ai thuộc hết các số ấy. Có hơn 300 triệu số [@cas2026]. Vậy mà chính con số đã nói với bạn, vì có người đã lắp vào nó một cái chuông báo. Trên đường đi từ trang giấy đến bàn phím, hai chữ số đổi chỗ cho nhau, và chữ số cuối không còn khớp nữa.

Bây giờ hãy lật ngược câu hỏi. Con số tiếp theo trong danh sách có chữ số cuối khớp. Nó đúng chưa? Bạn không biết. Bạn chỉ biết rằng cái chuông này không reo. Đằng sau mỗi con số trong mỗi cơ sở dữ liệu là một con người đã đọc một thứ, gõ một thứ, và có thể lúc ấy đang mệt.

::: figure fig:dbs-three-views {fig=f5-12-three-views-record width=1}
Muối ăn ba lần: cái lọ, một mẩu tinh thể, và bản ghi mà chương trình nhận được. Chỉ cái lọ mới là muối. Bản ghi là điều có người nói về muối.
:::

Trong chương này, chương trình của bạn ra khỏi nhà lần đầu tiên. Cho đến nay nó chỉ đọc những tệp nằm sẵn bên cạnh. Ở đây nó đặt câu hỏi cho một chương trình khác và nhận câu trả lời. Chương trình kia lúc đầu nằm ngay trên máy tính của bạn, một máy chủ tập dượt nho nhỏ mà bạn tự khởi động. Nó cố ý có những thói xấu. Khi chương trình của bạn sống chung được với nó, bạn cho chương trình ra ngoài để hỏi một câu thật, về một tinh thể nước đá. Và mỗi lần có câu trả lời về, bạn hỏi ba điều. Ai nói thế? Tôi có kiểm tra được không? Nếu nó sai thì tôi đã thấy gì?

Như mọi khi, không có máy tính bạn vẫn theo được hết. Kết quả in ra nào cũng có sẵn trên trang.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một bản ghi và nói ai khẳng định điều gì, theo nguồn nào, từ khi nào;
- viết một chương trình đi hỏi một dịch vụ, và hiểu được "không tìm thấy", "đã dời chỗ" và "nhanh quá";
- đọc quy định của một nơi trước đã, hỏi thong thả, và không bao giờ hỏi một điều hai lần;
- tìm ra một con số sai nhờ một tổng, một định luật, hoặc một nguồn thứ hai;
- ghép hai danh sách theo một khoá, và đếm xem đã mất những gì.

## Bạn đã sẵn sàng chưa?

1. Ba phần của một số CAS trông như thế nào, và phần nào là chữ số kiểm tra?
2. Cái nào nói nhiều hơn về cấu tạo của một phân tử: số CAS hay InChIKey của nó?
3. Làm sao tính khối lượng riêng từ khối lượng và thể tích? 18,0 g nước chiếm 18,1 mL thì khối lượng riêng là bao nhiêu?
4. Một chương trình đọc một bảng từ một tệp. Nó gặp một dòng có hai cột thay vì ba. Nó nên làm gì?

Trả lời. Câu 1: hai đến bảy chữ số, rồi hai, rồi một, và chữ số cuối là chữ số kiểm tra (@def:smi-cas-number). Câu 2: InChIKey, vì một chương trình tính nó ra từ cấu tạo. Số CAS là con số trong một sổ đăng kí và không nói gì về các liên kết (@sec:smi-cas). Câu 3: bạn chia, $18{,}0 / 18{,}1 = \qty{0.994}{g/mL}$. Câu 4: nó nên dừng lại, nêu dòng ấy, và nói ở đó đáng lẽ phải có gì. Nó không nên đoán. Đó là quy tắc cho mọi thông báo ở Chương 1 (@sec:hlo-messages).

## Dự đoán

Một chương trình có một lỗi nhỏ. Nó phải lấy một bản ghi từ một dịch vụ công cộng rồi dừng. Nhưng dòng có chữ "dừng" bị thiếu, nên nó cứ hỏi đi hỏi lại đúng bản ghi ấy. Mỗi câu trả lời mất một phần mười giây. Trong lúc chủ nó ăn trưa một tiếng, nó gửi đi bao nhiêu câu hỏi? Hãy viết ra một con số ước đoán trước khi tính. Rồi hãy nghĩ đến người ở đầu bên kia đang xem nhật kí. Phép tính nằm ở @ex:dbs-loop.
