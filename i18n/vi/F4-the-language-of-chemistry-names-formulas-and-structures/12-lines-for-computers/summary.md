---
title: Tóm tắt
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/summary.md
source_hash: 823c5507
translator: agent:vi-2026-12
reviewed_by: ""
---

Người bạn ở đầu dây bên kia đã vẽ caffeine từ 28 từ, và bây giờ bạn biết điều đó diễn ra thế nào. Một dòng là một đường đi qua danh sách các nguyên tử và liên kết. Bên cạnh nó còn ba mã nữa, và @fig:smi-summary xếp bốn mã theo việc chúng làm.

::: figure fig:smi-summary {fig=f4-12-summary-describe-or-point width=1}
Mã mô tả và mã trỏ tới, cho cùng một chất. Các mũi tên cho biết từ mã nào làm ra được mã nào.
:::

- *Danh sách.* Các nguyên tử có số và các liên kết giữa chúng là đủ để vẽ một phân tử. Trong danh sách không có độ dài, góc và phép xoay của mạch, và cũng không có tay.
- *Vừa đi vừa viết.* Láng giềng trong SMILES là láng giềng trong phân tử. `=` và `#` là liên kết đôi và liên kết ba, còn ngoặc tròn là một lối rẽ.
- *Hydrogen.* Chữ cái trần thì được thêm hydrogen cho đủ. Trong ngoặc vuông không có gì được thêm vào.
- *Vòng.* Cắt một liên kết và cho hai đầu cùng một chữ số. Một phân tử có $n$ nguyên tử và $m$ liên kết cần $m - n + 1$ chỗ cắt. Chữ nhỏ là của một vòng như benzene.
- *Tay.* Nhìn từ láng giềng đứng đầu tiên. Với `@`, các láng giềng kia đi ngược chiều kim đồng hồ, với `@@` thì theo chiều kim đồng hồ. Mỗi lần đổi chỗ hai láng giềng thì dấu đổi. Các gạch `/` và `\` cho biết hai phía của một liên kết đôi.
- *Nhiều dòng.* Ethanol có bốn, aspirin có 304. Một dòng chính tắc chỉ là duy nhất đối với một chương trình.
- *InChI.* Một chương trình đánh số các nguyên tử theo những quy tắc cố định, rồi viết công thức, các liên kết, các hydrogen và tay thành từng lớp. Ai chạy chương trình cũng được cùng một dòng.
- *InChIKey.* 14 chữ cái cho công thức và liên kết, 8 cho tay và đồng vị, 2 cho loại và phiên bản, 1 cho $\ce{H+}$. Không đọc ngược được nó.
- *Số CAS.* Một con số từ một sổ đăng kí. Bỏ chữ số cuối ra, rồi nhân mỗi chữ số với vị trí của nó, đếm từ bên phải. Chữ số cuối của tổng là chữ số kiểm tra.

## Mỗi mã không làm được gì

| Mã | Nó không dùng được khi | Điều gì giúp được |
| -------- | ------------------------ | ------------------------ |
| SMILES | hai người so các chữ cái | so hình vẽ, hoặc so các dòng của cùng một chương trình |
| InChI | chất ấy là một phức chất, một chất dẻo hay một hỗn hợp | tên, và một lời mô tả |
| InChIKey | hai dạng khác nhau ở một kim loại, hoặc người này vẽ ion và người kia vẽ liên kết | số CAS, và xem cả hai hình vẽ |
| số CAS | con số đúng nằm trên trang sai | công thức và khoá |

Các quy tắc viết dòng là những quy ước, và một cộng đồng khác có thể quy ước khác đi. Cách đếm chỗ cắt thì không phải là quy ước. Nó đúng với mọi phân tử, và cách đếm ở @der:smi-check-digit cũng đúng với mọi con số.

## Năm câu hỏi cho ngày mai

Hãy trả lời khi đã gấp sách, một ngày sau hôm nay. Câu trả lời nằm ở mục ghi trong ngoặc.

1. Viết ba dòng khác nhau cho propan-2-ol. (@sec:smi-branch)
2. Số 1 trong `C1CCCCC1` nói điều gì, và không nói điều gì? (@sec:smi-ring)
3. Bạn đổi chỗ hai láng giềng của một tâm trong dòng mà vẫn muốn giữ phân tử ấy. Bạn phải làm gì? (@sec:smi-exchange)
4. Phần giữa của một khoá là UHFFFAOYSA. Bạn biết gì về nguồn của nó? (@sec:smi-key)
5. 50-78-2 có thể là một số CAS không? Chữ số cuối của nó không tìm ra những lỗi nào? (@sec:smi-cas)
